package hooks

import (
	"fmt"
	"os"
	"path/filepath"
	"slices"
	"strings"

	"github.com/aryan-binazir/cc-config/agent-hooks/internal/shell"
)

// prSkillDirs are where each harness installs skills, relative to home. agy
// reads its own; Claude Code, Codex, and pi share Ar's skill links.
var prSkillDirs = map[bool][]string{
	true:  {".gemini/config/skills"},
	false: {".claude/skills", ".codex/skills", ".pi/agent/skills"},
}

var prBody = hook{name: "pr-body", phase: "pre", override: "pr-body", check: func(c *ctx, inv shell.Invocation) string {
	pr := parseGh(inv)
	if pr == nil || (pr.path != "pr create" && pr.path != "pr edit") {
		return ""
	}
	skill, headings := c.prSkill()
	if len(headings) == 0 {
		return ""
	}
	body, known, given := prBodyText(inv, pr)
	if (!given && pr.path == "pr edit") || (given && !known) {
		return ""
	}
	missing := slices.DeleteFunc(slices.Clone(headings), func(h string) bool { return hasLine(body, h) })
	if len(missing) == 0 {
		return ""
	}
	return fmt.Sprintf("Write the PR body with the `pr` skill (%s) and pass it with --body or --body-file. Missing: %s. If this repository has its own PR template, rerun with AGENT_HOOKS_ALLOW=pr-body.", skill, strings.Join(missing, ", "))
}}

// prSkill finds the installed pr skill and the section headings of its body
// template: the `## ` lines of its first markdown code block.
func (c *ctx) prSkill() (path string, headings []string) {
	if c.opts.Home == "" {
		return "", nil
	}
	for _, dir := range prSkillDirs[c.call.agy] {
		path = filepath.Join(c.opts.Home, dir, "pr", "SKILL.md")
		data, err := os.ReadFile(path)
		if err != nil {
			continue
		}
		_, template, found := strings.Cut(string(data), "```markdown\n")
		template, _, _ = strings.Cut(template, "```")
		if !found {
			continue
		}
		for _, line := range strings.Split(template, "\n") {
			if strings.HasPrefix(line, "## ") {
				headings = append(headings, strings.TrimSpace(line))
			}
		}
		return path, headings
	}
	return "", nil
}

// prBodyText reads the body gh would send: the last --body, else the last
// --body-file, from a here-document when it is "-". known is false when the
// body depends on an expansion or a file the hook cannot read.
func prBodyText(inv shell.Invocation, pr *ghCmd) (body string, known, given bool) {
	if bodies := pr.vals["--body"]; len(bodies) > 0 {
		b := bodies[len(bodies)-1]
		return b.Val, !b.Dynamic, true
	}
	files := pr.vals["--body-file"]
	if len(files) == 0 {
		return "", true, false
	}
	f := files[len(files)-1]
	switch {
	case f.Dynamic:
		return "", false, true
	case f.Val == "-":
		if inv.Stdin == nil || inv.StdinDynamic {
			return "", false, true
		}
		return *inv.Stdin, true, true
	}
	path := f.Val
	if !filepath.IsAbs(path) {
		if inv.Cwd == "" {
			return "", false, true
		}
		path = filepath.Join(inv.Cwd, path)
	}
	data, err := os.ReadFile(path)
	return string(data), err == nil, true
}

func hasLine(text, want string) bool {
	for _, line := range strings.Split(text, "\n") {
		if strings.TrimSpace(line) == want {
			return true
		}
	}
	return false
}
