# Codex Control

Concept repository for a Linux supervisor that coordinates structured agentic coding loops and uses executable tests as the completion boundary.

> **Status:** design placeholder. No implementation has been published in this repository yet.

## Intended workflow

```text
task
  -> analysis
  -> reflection
  -> implementation
  -> generated or adapted test harness
  -> execute and inspect evidence
  -> continue, correct, retry or stop
```

The intended controller sits outside the coding agent and keeps authority over process state, retries and termination. A secondary coding model may create or adapt the test harness after each resolution loop, while the supervisor evaluates concrete results before advancing.

## Design goals

- Explicit analysis, reflection and implementation phases.
- Test-backed progress rather than completion by assertion.
- Bounded retries and observable state transitions.
- Separation between the supervising process and coding agents.
- Reproducible logs and failure evidence.
- Safe termination when validation cannot establish success.

## Current limitations

This README describes the project direction only. There is currently no committed supervisor, protocol, test runner or validated integration. Future implementation details should be treated as proposals until code and executable evidence are added.

## License

Future original code and the contents of this repository are available under the [PolyForm Noncommercial License 1.0.0](LICENSE). Commercial use, compensated professional use, and use intended to provide a commercial advantage require separate permission from the copyright holder.
