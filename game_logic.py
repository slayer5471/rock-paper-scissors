"""Pure game rules for Rock, Paper, Scissors."""

MOVES = ("rock", "paper", "scissors")

_BEATS = {
    "rock": "scissors",
    "paper": "rock",
    "scissors": "paper",
}


def determine_winner(player_move: str, computer_move: str) -> str:
    """Return 'player', 'computer' or 'draw' for a valid pair of moves."""
    player = player_move.strip().lower()
    computer = computer_move.strip().lower()

    if player not in MOVES:
        raise ValueError(f"Invalid player move: {player_move!r}")
    if computer not in MOVES:
        raise ValueError(f"Invalid computer move: {computer_move!r}")

    if player == computer:
        return "draw"
    if _BEATS[player] == computer:
        return "player"
    return "computer"
