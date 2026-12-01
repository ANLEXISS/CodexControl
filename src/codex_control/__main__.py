from __future__ import annotations

import argparse
import json

from .state import SupervisorState


def main() -> None:
    parser = argparse.ArgumentParser(description="Inspect an initial bounded supervisor state")
    parser.add_argument("--max-attempts", type=int, default=3)
    args = parser.parse_args()
    state = SupervisorState(max_attempts=args.max_attempts)
    print(json.dumps({"phase": state.phase, "attempt": state.attempt, "max_attempts": state.max_attempts}))


if __name__ == "__main__":
    main()
