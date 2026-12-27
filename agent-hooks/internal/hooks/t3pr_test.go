package hooks

import (
	"path/filepath"
	"strings"
	"testing"
)

func TestT3PushBeforeCreate(t *testing.T) {
	r := newRepo(t)
	dir := filepath.Join(r.root, "other")
	r.git("worktree", "add", "-b", "amb/topic", dir, "origin/main")
	args := map[string]any{"head": "amb/topic"}
	request := map[string]any{"tool_name": "mcp__t3-code__pull_request_create", "tool_input": args, "cwd": r.dir}
	check := func(wantBlock bool) {
		t.Helper()
		res := runOpts(t, Options{Phase: "pre"}, request)
		if wantBlock {
			if !blocked(t, res, "t3-pr-push") || !strings.Contains(res.Stderr, "git push") || !strings.Contains(res.Stderr, "retry") {
				t.Fatalf("missing push and retry guidance: %+v", res)
			}
		} else if res.Exit != 0 || res.Stderr != "" {
			t.Fatalf("unexpected block: %+v", res)
		}
	}
	check(true)
	gitIn(t, dir, "push", "-u", "origin", "amb/topic")
	check(false)
	gitIn(t, dir, "commit", "--allow-empty", "-m", "ahead")
	delete(args, "head")
	request["cwd"] = dir
	request["tool_name"] = "mcp__t3_code__pull_request_create"
	check(true)
	gitIn(t, dir, "push")
	check(false)
}

func TestT3OnlyLocalPublicPR(t *testing.T) {
	r := newRepo(t)
	r.git("switch", "-c", "topic")
	for _, args := range []map[string]any{
		{"private": true},
		{"environmentId": "another-machine"},
		{"head": "not-local"},
	} {
		req := map[string]any{"tool_name": "mcp__t3-code__pull_request_create", "cwd": r.dir, "tool_input": args}
		if got := run(t, "t3-pr-push", req); got.Exit != 0 {
			t.Errorf("%v: %+v", args, got)
		}
	}
	for _, tc := range []struct {
		tool  string
		args  map[string]any
		block bool
	}{
		{"mcp_t3-code_pull_request_create", map[string]any{}, true},
		{"call_mcp_tool", map[string]any{"ServerName": "t3-code", "ToolName": "tool_call", "Arguments": map[string]any{"name": "pull_request_create"}}, true},
		{"call_mcp_tool", map[string]any{"ServerName": "other", "ToolName": "tool_call", "Arguments": map[string]any{"name": "pull_request_create"}}, false},
		{"mcp_t3_code_tool_call", map[string]any{"name": " pull_request_create "}, true},
		{"mcp_t3_code_tool_call", map[string]any{"name": "pull_request_create", "arguments": nil}, false},
		{"mcp_t3-code_tool_call", map[string]any{"name": "pull_request_read", "arguments": map[string]any{}}, false},
		{"mcp_other_tool_call", map[string]any{"name": "pull_request_create", "arguments": map[string]any{}}, false},
		{"mcp_t3-code_tool_call", map[string]any{"name": "pull_request_create", "arguments": map[string]any{"head": "topic"}}, true},
		{"call_mcp_tool", map[string]any{"ServerName": "t3-code", "ToolName": "pull_request_create", "Arguments": map[string]any{"head": "topic"}}, true},
		{"call_mcp_tool", map[string]any{"ServerName": "other", "ToolName": "pull_request_create", "Arguments": map[string]any{}}, false},
		{"call_mcp_tool", map[string]any{"ServerName": "t3-code", "ToolName": "pull_request_create", "Arguments": map[string]any{"head": "main"}}, false},
		{"mcp_t3_code_pull_request_read", map[string]any{}, false},
	} {
		req := agyPayload(tc.tool, tc.args)
		req["cwd"] = r.dir
		got := run(t, "t3-pr-push", req)
		if got.Exit != 0 || strings.Contains(got.Stdout, `"deny"`) != tc.block {
			t.Errorf("%v: %+v", req, got)
		}
	}
}

func TestT3DeferredPushTarget(t *testing.T) {
	r := newRepo(t)
	r.git("branch", "topic")
	args := map[string]any{"head": "topic"}
	wrapper := map[string]any{"name": "pull_request_create", "arguments": args}
	req := agyPayload("call_mcp_tool", map[string]any{
		"ServerName": "t3_code", "ToolName": "tool_call", "Arguments": wrapper,
	})
	req["cwd"] = r.dir
	check := func(wantBlock bool) {
		t.Helper()
		got := runOpts(t, Options{Phase: "pre", Only: only("t3-pr-push"), Agy: true}, req)
		if got.Exit != 0 || strings.Contains(got.Stdout, `"deny"`) != wantBlock {
			t.Fatalf("want block=%v, got %+v", wantBlock, got)
		}
	}
	check(true)
	args["private"] = true
	check(false)
	delete(args, "private")
	args["environmentId"] = "another-machine"
	check(false)
	delete(args, "environmentId")
	r.git("push", "-u", "origin", "topic")
	check(false)
	r.git("remote", "add", "fork", filepath.Join(r.root, "remote.git"))
	r.git("config", "branch.topic.pushRemote", "fork")
	check(true)
}

func TestT3PushTarget(t *testing.T) {
	r := newRepo(t)
	r.git("switch", "-c", "topic")
	request := map[string]any{"tool_name": "mcp__codex_apps__t3_code_pull_request_create", "tool_input": map[string]any{}, "cwd": r.dir}
	check := func(wantBlock bool) {
		t.Helper()
		res := run(t, "t3-pr-push", request)
		if blocked(t, res, "t3-pr-push") != wantBlock {
			t.Errorf("want block=%v, got %+v", wantBlock, res)
		}
	}
	check(true)
	r.git("push", "-u", "origin", "topic")
	r.git("remote", "add", "fork", filepath.Join(r.root, "remote.git"))
	r.git("config", "branch.topic.pushRemote", "fork")
	check(true)
	r.git("config", "--unset", "branch.topic.pushRemote")
	r.git("commit", "--allow-empty", "-m", "remote ahead")
	r.git("push")
	r.git("switch", "main")
	r.git("branch", "-f", "topic", "main")
	request["tool_input"] = map[string]any{"head": "topic"}
	check(false)
	r.git("update-ref", "-d", "refs/remotes/origin/topic")
	check(true)
}

func TestT3SingleBranchClone(t *testing.T) {
	r := newRepo(t)
	dir := filepath.Join(r.root, "single")
	r.git("clone", "--single-branch", filepath.Join(r.root, "remote.git"), dir)
	gitIn(t, dir, "switch", "-c", "topic")
	gitIn(t, dir, "push", "-u", "origin", "topic")
	request := map[string]any{"tool_name": "mcp__t3-code__pull_request_create", "tool_input": map[string]any{}, "cwd": dir}
	res := run(t, "t3-pr-push", request)
	if !blocked(t, res, "t3-pr-push") || !strings.Contains(res.Stderr, "git remote set-branches --add") || !strings.Contains(res.Stderr, "git fetch") {
		t.Fatalf("missing tracking recovery: %+v", res)
	}
	gitIn(t, dir, "remote", "set-branches", "--add", "origin", "topic")
	gitIn(t, dir, "fetch", "origin")
	if got := run(t, "t3-pr-push", request); got.Exit != 0 {
		t.Fatalf("blocked after fetch: %+v", got)
	}
}
