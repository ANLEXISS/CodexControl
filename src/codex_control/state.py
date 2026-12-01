"""Pure state transitions; this module performs no external actions."""

from __future__ import annotations

from dataclasses import dataclass
from enum import StrEnum


class Phase(StrEnum):
    ANALYSIS = "analysis"
    REFLECTION = "reflection"
    IMPLEMENTATION = "implementation"
    VALIDATION = "validation"
    STOPPED = "stopped"


class Outcome(StrEnum):
    CONTINUE = "continue"
    SUCCEEDED = "succeeded"
    EXHAUSTED = "exhausted"


@dataclass(frozen=True, slots=True)
class SupervisorState:
    phase: Phase = Phase.ANALYSIS
    attempt: int = 1
    max_attempts: int = 3
    outcome: Outcome = Outcome.CONTINUE

    def __post_init__(self) -> None:
        if self.max_attempts < 1:
            raise ValueError("max_attempts must be at least one")
        if not 1 <= self.attempt <= self.max_attempts:
            raise ValueError("attempt must be within the configured bound")


def advance(state: SupervisorState, *, validation_passed: bool | None = None) -> SupervisorState:
    """Advance one deterministic phase and stop at success or retry exhaustion."""
    if state.phase is Phase.STOPPED:
        return state
    if state.phase is Phase.ANALYSIS:
        return SupervisorState(Phase.REFLECTION, state.attempt, state.max_attempts)
    if state.phase is Phase.REFLECTION:
        return SupervisorState(Phase.IMPLEMENTATION, state.attempt, state.max_attempts)
    if state.phase is Phase.IMPLEMENTATION:
        return SupervisorState(Phase.VALIDATION, state.attempt, state.max_attempts)
    if validation_passed is None:
        raise ValueError("validation_passed is required in the validation phase")
    if validation_passed:
        return SupervisorState(Phase.STOPPED, state.attempt, state.max_attempts, Outcome.SUCCEEDED)
    if state.attempt == state.max_attempts:
        return SupervisorState(Phase.STOPPED, state.attempt, state.max_attempts, Outcome.EXHAUSTED)
    return SupervisorState(Phase.ANALYSIS, state.attempt + 1, state.max_attempts)
