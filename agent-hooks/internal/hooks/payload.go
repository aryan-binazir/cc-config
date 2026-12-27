package hooks

import (
	"encoding/json"
	"strings"

	"mvdan.cc/sh/v3/syntax"
)

type call struct {
	t3PR    map[string]json.RawMessage
	agy     bool
	sources []source
	cwd     string
}

type source struct {
	text       string
	keystrokes bool
}

func (c call) text() string {
	texts := make([]string, len(c.sources))
	for i, s := range c.sources {
		texts[i] = s.text
	}
	return strings.Join(texts, "\n")
}

// shellTools are the tool names whose input runs in, or types into, a shell:
// Claude Code's Bash, Codex's Bash/exec_command/shell/write_stdin, pi's bash.
var shellTools = map[string]bool{
	"Bash": true, "bash": true, "shell": true, "local_shell": true, "exec_command": true, "write_stdin": true,
}

type payload struct {
	ToolName  string                     `json:"tool_name"`
	ToolInput map[string]json.RawMessage `json:"tool_input"`
	Cwd       string                     `json:"cwd"`
	ToolCall  *struct {
		Name string                     `json:"name"`
		Args map[string]json.RawMessage `json:"args"`
	} `json:"toolCall"`
}

func decode(data []byte) call {
	var p payload
	if json.Unmarshal(data, &p) != nil {
		return call{}
	}
	if p.ToolCall != nil {
		return decodeAgy(p.ToolCall.Name, p.ToolCall.Args, p.Cwd)
	}
	c := call{cwd: p.Cwd}
	switch p.ToolName {
	case "mcp__t3-code__pull_request_create", "mcp__t3_code__pull_request_create",
		"mcp__codex_apps__t3_code_pull_request_create", "t3-code.pull_request_create":
		c.t3PR = p.ToolInput
		return c
	}
	if !shellTools[p.ToolName] {
		return c
	}
	for _, key := range []string{"command", "cmd", "chars"} {
		if src, ok := commandText(p.ToolInput[key]); ok {
			c.sources = append(c.sources, source{text: src, keystrokes: key == "chars"})
		}
	}
	return c
}

func deferredPR(args map[string]json.RawMessage) map[string]json.RawMessage {
	var name string
	if json.Unmarshal(args["name"], &name) != nil || strings.TrimSpace(name) != "pull_request_create" {
		return nil
	}
	// T3 defaults omitted arguments to {}, so the current branch applies.
	if args["arguments"] == nil {
		return map[string]json.RawMessage{}
	}
	var pr map[string]json.RawMessage
	if json.Unmarshal(args["arguments"], &pr) != nil {
		return nil
	}
	return pr
}

func decodeAgy(tool string, args map[string]json.RawMessage, cwd string) call {
	c := call{agy: true}
	if tool == "call_mcp_tool" {
		var server, name string
		var input map[string]json.RawMessage
		if json.Unmarshal(args["ServerName"], &server) != nil || (server != "t3-code" && server != "t3_code") ||
			json.Unmarshal(args["ToolName"], &name) != nil || json.Unmarshal(args["Arguments"], &input) != nil {
			return c
		}
		tool, args = "mcp_"+server+"_"+name, input
	}
	switch tool {
	case "mcp_t3-code_pull_request_create", "mcp_t3_code_pull_request_create":
		c.cwd, c.t3PR = cwd, args
	case "mcp_t3-code_tool_call", "mcp_t3_code_tool_call":
		c.cwd, c.t3PR = cwd, deferredPR(args)
	case "run_command":
		c.add(args["CommandLine"], false)
		var cwd string
		if json.Unmarshal(args["Cwd"], &cwd) == nil {
			c.cwd = cwd
		}
	case "manage_task":
		var action string
		if json.Unmarshal(args["Action"], &action) == nil && action == "send_input" {
			c.add(args["Input"], true)
		}
	}
	return c
}

func (c *call) add(raw json.RawMessage, keystrokes bool) {
	var s string
	if json.Unmarshal(raw, &s) == nil && s != "" {
		c.sources = append(c.sources, source{text: s, keystrokes: keystrokes})
	}
}

func commandText(raw json.RawMessage) (string, bool) {
	if len(raw) == 0 {
		return "", false
	}
	var s string
	if json.Unmarshal(raw, &s) == nil {
		return s, s != ""
	}
	var argv []string
	if json.Unmarshal(raw, &argv) != nil || len(argv) == 0 {
		return "", false
	}
	quoted := make([]string, len(argv))
	for i, arg := range argv {
		q, err := syntax.Quote(arg, syntax.LangBash)
		if err != nil {
			q = "'" + strings.ReplaceAll(arg, "'", `'\''`) + "'"
		}
		quoted[i] = q
	}
	return strings.Join(quoted, " "), true
}
