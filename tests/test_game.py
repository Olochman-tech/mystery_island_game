import unittest

from game import (
    new_game,
    calculate_energy,
    can_enter_lighthouse,
    move_player,
    collect_item,
    light_beacon,
    lose_if_exhausted,
    rest_at_cave,
)


class TestMysteryIsland(unittest.TestCase):
    def setUp(self):
        self.state = new_game("Alex")

    def test_new_game_starts_with_five_energy(self):
        self.assertEqual(self.state["energy"], 5)

    def test_new_game_starts_on_beach(self):
        self.assertEqual(self.state["location"], "Beach")

    def test_new_game_inventory_is_empty(self):
        self.assertEqual(self.state["inventory"], [])

    def test_energy_never_goes_below_zero(self):
        self.assertEqual(calculate_energy(3, 5), 0)

    def test_lighthouse_requires_lantern_and_energy(self):
        self.assertFalse(can_enter_lighthouse(False, 2))
        self.assertFalse(can_enter_lighthouse(True, 0))
        self.assertTrue(can_enter_lighthouse(True, 1))

    def test_invalid_move_does_not_cost_energy(self):
        moved, _ = move_player(self.state, "Cave")
        self.assertFalse(moved)
        self.assertEqual(self.state["energy"], 5)

    def test_valid_move_costs_one_energy(self):
        moved, _ = move_player(self.state, "Jungle")
        self.assertTrue(moved)
        self.assertEqual(self.state["energy"], 4)

    def test_rope_can_be_collected_only_once(self):
        first, _ = collect_item(self.state, "rope")
        second, _ = collect_item(self.state, "rope")
        self.assertTrue(first)
        self.assertFalse(second)
        self.assertEqual(self.state["inventory"].count("rope"), 1)

    def test_cannot_cross_bridge_without_rope(self):
        moved, _ = move_player(self.state, "Jungle")
        self.assertTrue(moved)
        moved, _ = move_player(self.state, "Old Bridge")
        self.assertFalse(moved)

    def test_cannot_light_beacon_without_lantern(self):
        self.state["location"] = "Lighthouse"
        success, _ = light_beacon(self.state)
        self.assertFalse(success)
        self.assertFalse(self.state["won"])

    def test_beacon_can_be_lit_with_lantern_at_lighthouse(self):
        self.state["location"] = "Lighthouse"
        self.state["inventory"].append("lantern")
        success, _ = light_beacon(self.state)
        self.assertTrue(success)
        self.assertTrue(self.state["won"])
        self.assertTrue(self.state["game_over"])

    def test_resting_in_cave_recovers_energy_once(self):
        self.state["location"] = "Cave"
        self.state["energy"] = 2
        success, _ = rest_at_cave(self.state)
        self.assertTrue(success)
        self.assertEqual(self.state["energy"], 4)
        success, _ = rest_at_cave(self.state)
        self.assertFalse(success)
        self.assertEqual(self.state["energy"], 4)

    def test_resting_outside_cave_is_rejected(self):
        success, _ = rest_at_cave(self.state)
        self.assertFalse(success)
        self.assertEqual(self.state["energy"], 5)

    def test_exhaustion_causes_game_over(self):
        self.state["energy"] = 0
        self.assertTrue(lose_if_exhausted(self.state))
        self.assertTrue(self.state["game_over"])
        self.assertEqual(self.state["energy"], 0)


if __name__ == "__main__":
    unittest.main()
