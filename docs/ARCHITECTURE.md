# Architecture

Codex Control separates orchestration authority from any coding agent. The
supervisor owns phase transitions, retry limits, evidence intake and terminal
state. Adapters may propose work or execute explicitly allowed operations, but
they must not decide that their own output is successful.

The current prototype is a pure state machine:

```text
analysis -> reflection -> implementation -> validation
   ^                                           |
   |---------------- failed, bounded ----------|
                                               -> stopped
```

There is intentionally no process runner yet. A future runner must use explicit
argument arrays, bounded time and output, a per-task working directory and an
allowlist. Validation evidence must record the command, exit status and artifact
hashes without storing secrets.

## Authority boundaries

- The supervisor owns retries and termination.
- An agent may propose a patch, but cannot mark validation as passed.
- A test adapter reports evidence; it does not broaden permissions.
- Exhaustion and malformed evidence fail closed.
