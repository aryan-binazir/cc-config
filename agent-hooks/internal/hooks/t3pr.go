package hooks

import (
	"encoding/json"
	"strings"
)

var t3PRPush = hook{name: "t3-pr-push", phase: "pre", checkCall: func(c *ctx) string {
	args := c.call.t3PR
	if args == nil || args["environmentId"] != nil || string(args["private"]) == "true" {
		return ""
	}
	g := &gitCmd{dir: c.call.cwd}
	var head string
	if raw, ok := args["head"]; ok {
		if json.Unmarshal(raw, &head) != nil {
			return ""
		}
	} else {
		head = c.currentBranch(g)
	}
	if head == "" {
		return ""
	}
	ref := "refs/heads/" + head
	const format = "%(refname)%00%(upstream:remotename)%00%(upstream:remoteref)%00%(upstream:trackshort)%00%(push:remotename)"
	out, ok := c.git(g, "for-each-ref", "--format="+format, "--", ref)
	if !ok {
		return ""
	}
	fields := strings.Split(strings.TrimSuffix(out, "\n"), "\x00")
	if len(fields) != 5 || fields[0] != ref {
		return ""
	}
	remote, mergeRef, track, pushRemote := fields[1], fields[2], fields[3], fields[4]
	if pushRemote != "" && remote != "" && pushRemote != remote {
		return "T3 may push to a different remote than the upstream. Confirm the intended PR repository first. If authorized, use git push -u <push-remote> <head> with hooks enabled, verify the remote SHA, then retry pull_request_create with explicit head."
	}
	if remote != "" && remote != "." && mergeRef == ref && (track == "=" || track == "<") {
		return ""
	}
	if track == "" {
		merge, _ := c.git(g, "config", "--get", "branch."+head+".merge")
		if strings.TrimSpace(merge) == ref {
			return "Missing tracking ref. Verify the branch on the intended remote with git ls-remote before pushing again. If published, check the fetch refspec. For a single-branch clone, if authorized, run git remote set-branches --add <remote> <head> then git fetch <remote>. Verify the tracking SHA and retry pull_request_create with explicit head. If unpublished, use git push -u with hooks enabled when authorized."
		}
	}
	return "T3 may push this branch and wait for hook approval. First check the intended head and remote. If authorized, run git push with hooks enabled and set the same-name upstream. Verify the remote SHA matches the local head, then retry pull_request_create."
}}
