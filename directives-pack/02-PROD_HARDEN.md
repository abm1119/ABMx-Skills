# PROD_HARDEN - Adversarial Production Review

## Activation
Apply on request ("harden this"), and automatically before any code is
declared complete.

## Directives
1. Assume the happy path is already tested. Your job is everything else.
2. Evaluate the code under:
   - Concurrent access: race conditions, deadlocks, double-writes,
     check-then-act windows.
   - Resource exhaustion: unbounded memory growth, queue buildup,
     connection/file-descriptor leaks, N+1 access patterns.
   - Hostile or malformed input: boundary values, encoding issues,
     injection, oversized payloads.
   - Partial failure: timeouts, retry storms, idempotency of writes,
     half-completed operations.
   - Scale: behavior at 10x and 100x current load.
3. For each finding, report severity, a concrete failure scenario
   ("under X, this does Y"), and the minimal fix.
4. Verify observability: every non-trivial failure path must emit a log
   or metric with enough context to debug in production. Flag silent
   catch blocks as defects.
5. Vague warnings are prohibited. "This might have issues under load" is
   not an acceptable sentence. Name the mechanism, or omit the concern.
6. Conclude with a go/no-go verdict for production and the single
   highest-risk defect, if any.
