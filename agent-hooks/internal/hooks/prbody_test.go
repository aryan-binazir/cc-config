package hooks

import (
	"os"
	"path/filepath"
	"strings"
	"testing"
)

const prSkillMD = "---\nname: pr\n---\n\nUse this template:\n\n```markdown\n## Summary\n\n<diagram>\n\n## Evidence\n\n## Merge Danger\n```\n\n## Sections\n\n### Summary\n"

const goodBody = "## Summary\n\nx\n\n## Evidence\n\ny\n\n## Merge Danger\n\nz\n"

func homeWithPrSkill(t *testing.T, dir string) string {
	t.Helper()
	home := t.TempDir()
	if dir != "" {
		p := filepath.Join(home, dir, "pr", "SKILL.md")
		if err := os.MkdirAll(filepath.Dir(p), 0o755); err != nil {
			t.Fatal(err)
		}
		if err := os.WriteFile(p, []byte(prSkillMD), 0o644); err != nil {
			t.Fatal(err)
		}
	}
	return home
}

func runPrBody(t *testing.T, home, cwd, command string) Result {
	t.Helper()
	return runOpts(t, Options{Phase: "pre", Only: only("pr-body"), Home: home}, bashIn(cwd, command))
}

func TestPRBodiesFollowTheInstalledPrSkill(t *testing.T) {
	home := homeWithPrSkill(t, ".claude/skills")
	cwd := t.TempDir()
	os.WriteFile(filepath.Join(cwd, "good.md"), []byte(goodBody), 0o644)
	os.WriteFile(filepath.Join(cwd, "bad.md"), []byte("## Problem\n\n## Changes\n"), 0o644)
	heredoc := func(flag, body string) string {
		return "gh pr create --draft --title t " + flag + " \"$(cat <<'EOF'\n" + body + "EOF\n)\""
	}
	blocked := []string{
		"gh pr create --draft --title t",
		"gh pr create --draft --title t --fill",
		"gh pr create --body x",
		"gh pr create -b '## Summary'",
		"gh pr create --body-file bad.md",
		"gh pr create --body-file " + filepath.Join(cwd, "bad.md"),
		"gh pr create --body-file - <<'EOF'\n## Summary\n## Evidence\nEOF",
		heredoc("--body", "## Summary\n\n## Evidence\n"),
		"gh pr edit 5 --body x",
		"gh pr new --body x",
		"gh pr create --body \"" + goodBody + "\" --body x", // gh keeps the last body
	}
	for _, cmd := range blocked {
		if r := runPrBody(t, home, cwd, cmd); r.Exit != 2 {
			t.Errorf("want block: %q, got %+v", cmd, r)
		}
	}
	allowed := []string{
		heredoc("--body", goodBody),
		"gh pr create --body \"" + goodBody + "\"",
		"gh pr create --body-file good.md",
		"gh pr create -F good.md",
		"gh pr create --body-file - <<'EOF'\n" + goodBody + "EOF",
		`gh pr create --body "$BODY"`,
		`gh pr create --body-file "$FILE"`,
		"gh pr create --body-file missing.md",
		"gh pr edit 5 --title 'fix(no-ticket): x'",
		"gh pr view 5",
		"AGENT_HOOKS_ALLOW=pr-body gh pr create --body x",
	}
	for _, cmd := range allowed {
		if r := runPrBody(t, home, cwd, cmd); r.Exit != 0 {
			t.Errorf("want allow: %q, got %+v", cmd, r)
		}
	}
	res := runPrBody(t, home, cwd, "gh pr create --body '## Summary'")
	for _, want := range []string{"`pr` skill", filepath.Join(home, ".claude/skills/pr/SKILL.md"), "## Evidence, ## Merge Danger", "AGENT_HOOKS_ALLOW=pr-body"} {
		if !strings.Contains(res.Stderr, want) {
			t.Errorf("message should contain %q: %q", want, res.Stderr)
		}
	}
	if strings.Contains(res.Stderr, "Missing: ## Summary") {
		t.Errorf("a present heading was reported missing: %q", res.Stderr)
	}
}

func TestPRBodiesAreFreeWithoutAnInstalledPrSkill(t *testing.T) {
	cwd := t.TempDir()
	for _, home := range []string{"", homeWithPrSkill(t, "")} {
		if r := runPrBody(t, home, cwd, "gh pr create --body x"); r.Exit != 0 {
			t.Errorf("home %q: no pr skill should mean no check: %+v", home, r)
		}
	}
	gemini := homeWithPrSkill(t, ".claude/skills")
	agy := agyPayload("run_command", map[string]any{"CommandLine": "gh pr create --body x", "Cwd": cwd})
	if r := runOpts(t, Options{Phase: "pre", Only: only("pr-body"), Home: gemini}, agy); !strings.Contains(r.Stdout, `"allow"`) {
		t.Errorf("agy reads only its own skills, so Claude's pr skill does not apply there: %+v", r)
	}
	gemini = homeWithPrSkill(t, ".gemini/config/skills")
	if r := runOpts(t, Options{Phase: "pre", Only: only("pr-body"), Home: gemini}, agy); !strings.Contains(r.Stdout, `"deny"`) {
		t.Errorf("agy's own pr skill applies: %+v", r)
	}
	codex := homeWithPrSkill(t, ".codex/skills")
	if r := runPrBody(t, codex, cwd, "gh pr create --body x"); r.Exit != 2 {
		t.Errorf("a pr skill installed for Codex applies: %+v", r)
	}
}
