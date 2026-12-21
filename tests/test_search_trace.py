from dataclasses import FrozenInstanceError
from unittest import TestCase

from search_trace import SearchStep


class TestSearchStep(TestCase):
    """Test the correctness and immutability of A* search snapshots."""

    def test_initial_state(self):
        # Create a snapshot before the search starts.
        step = SearchStep(
            step_index=0,
            current=None,
            open_nodes=frozenset({(0, 0)}),
            closed_nodes=frozenset(),
            g_scores={(0, 0): 0},
            h_scores={(0, 0): 8},
        )

        assert step.step_index == 0
        assert step.current is None
        assert step.open_nodes == {(0, 0)}
        assert not step.closed_nodes

        # Verify that f is automatically calculated as g + h.
        assert step.f_scores[(0, 0)] == 8

    def test_first_expansion(self):
        # Simulate the search state after expanding the start node.
        step = SearchStep(
            step_index=1,
            current=(0, 0),
            open_nodes=frozenset({(1, 0), (0, 1)}),
            closed_nodes=frozenset({(0, 0)}),
            g_scores={(0, 0): 0, (1, 0): 1, (0, 1): 1},
            h_scores={(0, 0): 8, (1, 0): 7, (0, 1): 7},
        )

        assert step.current in step.closed_nodes

        # Open and closed nodes must not overlap.
        assert step.open_nodes.isdisjoint(step.closed_nodes)

        assert step.f_scores == {
            (0, 0): 8, (1, 0): 8, (0, 1): 8
        }

    def test_snapshot_is_independent_of_live_costs(self):
        # Create mutable cost dictionaries.
        g = {(0, 0): 0}
        h = {(0, 0): 8}

        step = SearchStep(
            0, None, frozenset({(0, 0)}), frozenset(), g, h
        )

        # Simulate changes to the original search state.
        g[(1, 0)] = 1
        h[(1, 0)] = 7
        g[(0, 0)] = 5
        h[(0, 0)] = 0

        # The previously created snapshot must remain unchanged.
        assert step.g_scores == {(0, 0): 0}
        assert step.h_scores == {(0, 0): 8}
        assert step.f_scores == {(0, 0): 8}

    def test_snapshot_is_read_only(self):
        step = SearchStep(
            0, None, frozenset({(0, 0)}), frozenset(),
            {(0, 0): 0}, {(0, 0): 8},
        )

        # Verify that frozen instance attributes cannot be reassigned.
        with self.assertRaises(FrozenInstanceError):
            step.step_index = 1

        # Verify that all cost mappings are read-only.
        for scores in (
            step.g_scores, step.h_scores, step.f_scores
        ):
            with self.assertRaises(TypeError):
                scores[(0, 0)] = 99

    def test_cost_maps_must_match(self):
        # Reject inconsistent cost mappings with missing node entries.
        with self.assertRaises(ValueError):
            SearchStep(
                0, None, frozenset({(0, 0)}), frozenset(),
                {(0, 0): 0}, {},
            )