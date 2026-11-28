"""Unit tests for the pure Rock, Paper, Scissors rules."""

import unittest

from game_logic import determine_winner


class DetermineWinnerTests(unittest.TestCase):
    def test_all_draws(self):
        for move in ("rock", "paper", "scissors"):
            with self.subTest(move=move):
                self.assertEqual(determine_winner(move, move), "draw")

    def test_player_wins(self):
        cases = (
            ("rock", "scissors"),
            ("paper", "rock"),
            ("scissors", "paper"),
        )
        for player, computer in cases:
            with self.subTest(player=player, computer=computer):
                self.assertEqual(determine_winner(player, computer), "player")

    def test_computer_wins(self):
        cases = (
            ("scissors", "rock"),
            ("rock", "paper"),
            ("paper", "scissors"),
        )
        for player, computer in cases:
            with self.subTest(player=player, computer=computer):
                self.assertEqual(determine_winner(player, computer), "computer")

    def test_moves_are_case_insensitive(self):
        self.assertEqual(determine_winner("ROCK", "scissors"), "player")

    def test_invalid_move_raises(self):
        with self.assertRaises(ValueError):
            determine_winner("lizard", "rock")


if __name__ == "__main__":
    unittest.main()
