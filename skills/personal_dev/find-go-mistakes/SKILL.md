---
name: find-go-mistakes
description: "Find reachable correctness, concurrency, resource and performance mistakes when reviewing, auditing or fixing Go."
---

Map scope, workspaces/modules (`go env GOWORK`, `go list -m`, `go list ./...`), packages, generated code, tests, repo rules and validation commands.

Dispatch one parallel read-only subagent per checklist section. Supply the same scope, map, rules and finding format, requesting only substantiated candidates with concrete paths for that section or “No findings.” If unavailable, run each pass yourself and disclose single-agent review.

## Checklist

1. **Organization/API** — shadowing, nesting, `init` side effects/order, speculative or producer-side interfaces, interface returns, `any`, accessor boilerplate, unnecessary generics/embedding/reflection/unsafe/cgo, brittle config APIs, utility packages, naming collisions, undocumented exports, lint/staticcheck signals.
2. **Values** — octal, overflow, precision, comparisons, conversions, typed nils, receivers, ambiguous zeroes. Check slice length/capacity, nil/empty contracts, preallocation, copying, append aliasing, retained backing arrays, exposed mutable storage, nil-map writes, map iteration order/mutation and retention after deletes.
3. **Flow/strings/functions** — range copies, addresses and evaluation timing, break targets, loop defers, early argument/receiver capture, cleanup masking errors, bytes/runes, Unicode, trim cutsets, substring retention, conversion/assembly costs, copied locks/state, named-result side effects and unnecessary filename coupling (`io.Reader`, `io.Writer`, `fs.FS`).
4. **Errors** — panic/recover misuse, library exits, broken wrapping or sentinel/type comparisons (`errors.Is/As`), double handling, stale shadowed returns, partial mutation, unchecked writes, scans, encoding, row iteration and cleanup.
5. **Concurrency/context** — scheduling costs, ownership, channel vs mutex, buffering/backpressure, cancellation, lifetime, panic/error propagation, loop capture, select nondeterminism, nil/notification channels, Cond/errgroup/WaitGroup misuse or omissions, races (including append, formatting and tests), copied synchronization, missing I/O context, unwanted background inheritance and parameter bags.
6. **Library/resources** — time units/comparisons, leaked or stale timers/tickers, loop `time.After`, JSON embedding/time/precision/unknown fields, lazy SQL connections, pooling, statements, NULLs, row errors, HTTP fallthrough after errors, transport defaults/timeouts, leaked bodies, rows, files, sockets, locks, transactions and statements.
7. **Tests/benchmarks** — isolation of slow/external suites, races, shuffle/parallel dependence, sleeps, missing table or external API cases, fixtures/cleanup, standard test helpers, timed setup, timer resets, allocations, optimized-away results, overfitting and observer effects.
8. **Runtime** — hot allocations, conversions, formatting, reflection, repeated compilation/parsing, concatenation, buffering, copies, N+1 calls, unbounded work/caches, backpressure, locality, false sharing, alignment, branches, instruction parallelism, escapes, inlining, pools, unsupported optimization claims, GC, GOMAXPROCS and container limits.

## Report

Deduplicate. Check reachability, caller guarantees and existing tests before filing. Sort `## Findings` by severity. Separate `## Uncertain` using the same fields.

- Severity (Critical/High/Medium/Low), confidence (High/Medium/Low), file:line, issue, failing scenario or cost, smallest fix and useful tests.

If clear, say `## No Findings` and identify coverage gaps. End `## Patch Prompt` with “Which finding do you want me to patch?”

## Patch

Only patch selected findings/files/classes. Preserve public behavior unless authorized. Prefer stricter project checks. Run package tests then `go test ./...`. Add `go test -race` on affected packages for concurrency, timers, handlers, caches or parallel tests. Benchmark only performance or material hot-path changes (`go test -bench 'BenchmarkName' -benchmem`). When cost/services limit verification run the relevant subset and name coverage and gaps.
