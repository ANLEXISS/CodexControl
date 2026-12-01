# Roadmap

1. Define a versioned task and evidence protocol.
2. Add an append-only JSONL event log with redaction and bounded size.
3. Implement a subprocess adapter with allowlisted executables and timeouts.
4. Add a disposable-worktree adapter and explicit write confirmation boundary.
5. Integrate one coding-agent adapter behind the same protocol.
6. Exercise cancellation, crashes, malformed evidence and retry exhaustion.

Each milestone requires executable tests. Network access, autonomous publishing
and production deployment are out of scope until the local safety boundary is
demonstrated.
