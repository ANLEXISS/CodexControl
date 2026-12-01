import unittest

from codex_control import Outcome, Phase, SupervisorState, advance


class StateTests(unittest.TestCase):
    def test_successful_cycle_stops(self):
        state = SupervisorState(max_attempts=2)
        for expected in (Phase.REFLECTION, Phase.IMPLEMENTATION, Phase.VALIDATION):
            state = advance(state)
            self.assertEqual(state.phase, expected)
        state = advance(state, validation_passed=True)
        self.assertEqual((state.phase, state.outcome), (Phase.STOPPED, Outcome.SUCCEEDED))

    def test_failed_validation_retries_with_bound(self):
        state = SupervisorState(Phase.VALIDATION, attempt=1, max_attempts=2)
        state = advance(state, validation_passed=False)
        self.assertEqual((state.phase, state.attempt), (Phase.ANALYSIS, 2))
        state = SupervisorState(Phase.VALIDATION, attempt=2, max_attempts=2)
        state = advance(state, validation_passed=False)
        self.assertEqual((state.phase, state.outcome), (Phase.STOPPED, Outcome.EXHAUSTED))

    def test_validation_requires_evidence(self):
        with self.assertRaises(ValueError):
            advance(SupervisorState(Phase.VALIDATION))

    def test_invalid_bounds_fail_closed(self):
        with self.assertRaises(ValueError):
            SupervisorState(max_attempts=0)


if __name__ == "__main__":
    unittest.main()
