# Contributing

Keep the supervisor deterministic and side-effect-free unless a change belongs
to a clearly named adapter. New adapters require explicit authority boundaries,
timeouts, output limits and tests for failure paths. Run
`python -m unittest discover -s tests -v` before submitting a change.
