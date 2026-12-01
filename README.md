# Codex Control

Concept repository for a Linux supervisor that coordinates structured agentic coding loops and uses executable tests as the completion boundary.

> **Status:** early executable prototype. The repository currently validates a
> deterministic state machine only; it does not yet launch coding agents or
> execute untrusted commands.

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

## Prototype

The first bounded prototype models phase transitions, retry limits and terminal
outcomes:

```bash
python -m unittest discover -s tests -v
python -m codex_control --max-attempts 3
```

It deliberately contains no shell runner, network integration or autonomous
write capability. See [`docs/ARCHITECTURE.md`](docs/ARCHITECTURE.md) and
[`ROADMAP.md`](ROADMAP.md).

## Current limitations

There is no coding-agent adapter, sandbox, persistent event log or validated
integration. The state machine is an executable design boundary, not a complete
supervisor. Future behavior remains a proposal until code and executable
evidence are added.

## License

Future original code and the contents of this repository are available under the [PolyForm Noncommercial License 1.0.0](LICENSE). Commercial use, including paid products or services built on the software, requires separate permission from the copyright holder.
