---
name: find-go-mistakes
description: Find reachable Go bugs, races, resource leaks and performance problems.
---

Check callers and tests. Rank findings by severity with file:line, a reachable failure or measured cost, and the smallest fix. Separate doubts and coverage gaps.

Patch only requested findings. Run `go test ./...`, plus `go test -race` on affected concurrent packages and `-bench <pattern> -benchmem` for performance changes.
