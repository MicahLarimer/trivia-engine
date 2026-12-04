
import unittest
import tempfile
from pathlib import Path

from player import Player
from storage import (
    save_players,
    load_players,
    save_game_history,
    load_game_history
)


class TestStorage(unittest.TestCase):

    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        self.players_file = Path(self.temp_dir.name) / "players.json"
        self.history_file = Path(self.temp_dir.name) / "game_history.json"

    def tearDown(self):
        self.temp_dir.cleanup()

    def test_save_and_load_players(self):
        player = Player("P001", "John")

        save_players([player], self.players_file)
        loaded_players = load_players(self.players_file)

        self.assertEqual(len(loaded_players), 1)
        self.assertEqual(loaded_players[0].name, "John")

    def test_save_and_load_game_history(self):
        game_record = {
            "game_date": "2026-12-03 15:00:00",
            "players": [
                {"player_id": "P001", "name": "John", "score": 20}
            ],
            "winner": "P001"
        }

        save_game_history(game_record, self.history_file)
        history = load_game_history(self.history_file)

        self.assertEqual(len(history), 1)
        self.assertEqual(history[0]["winner"], "P001")

    def test_update_existing_player(self):
        player = Player("P001", "John")
        save_players([player], self.players_file)

        player.record_game(20, True)
        save_players([player], self.players_file)

        loaded_players = load_players(self.players_file)

        self.assertEqual(len(loaded_players), 1)
        self.assertEqual(loaded_players[0].games_played, 1)
        self.assertEqual(loaded_players[0].total_points, 20)

    def test_preserve_existing_players(self):
        john = Player("P001", "John")
        sarah = Player("P002", "Sarah")

        save_players([john, sarah], self.players_file)
        save_players([john], self.players_file)

        loaded_players = load_players(self.players_file)

        self.assertEqual(len(loaded_players), 2)

        self.assertEqual(
            {player.player_id for player in loaded_players},
            {"P001", "P002"}
        )


if __name__ == "__main__":
    unittest.main()
