# Rock, Paper, Scissors — Desktop Game

A small desktop Rock, Paper, Scissors game built with Python and wxPython. Play a fixed number of rounds against a computer opponent that selects each move randomly.

This is an early GUI programming project. It is intended as a learning exercise, not an AI opponent: the computer does not learn or predict the player's behavior.

## Features

- wxPython desktop interface.
- Player name and configurable round count.
- Rock, Paper and Scissors moves.
- Score tracking for player wins, computer wins and draws.
- Rules and final-result dialogs.
- Replay support without restarting the application.
- Optional text-to-speech introduction.
- Optional background/celebration music when a local audio file is explicitly configured.

## Requirements

- Python.
- wxPython (required).
- pyttsx3 (optional, for text-to-speech).
- pygame (optional, for music playback).

The optional audio packages are imported only when their features are used, so the game can run without them.

## Setup

Clone the repository:

```bash
git clone https://github.com/slayer5471/rock-paper-scissors.git
cd rock-paper-scissors
```

Create and activate a virtual environment:

**Windows PowerShell**
```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
```

**Linux / macOS**
```bash
python3 -m venv .venv
source .venv/bin/activate
```

Install wxPython:

```bash
python -m pip install wxPython
```

Run the game:

```bash
python rock_paper_sizzor.py
```

If wxPython cannot be installed for your Python version or operating system, use a Python version for which wxPython provides a compatible package.

## Optional audio

Text-to-speech can be enabled by installing:

```bash
python -m pip install pyttsx3
```

Music is disabled by default. To enable it, install pygame and set `RPS_MUSIC_PATH` to an audio file on your own computer.

**Windows PowerShell**
```powershell
python -m pip install pygame
$env:RPS_MUSIC_PATH = "C:\\Path\\To\\Your\\Music.mp3"
python rock_paper_sizzor.py
```

**Linux / macOS**
```bash
python -m pip install pygame
export RPS_MUSIC_PATH="$HOME/Music/game-music.mp3"
python rock_paper_sizzor.py
```

The audio file is not included in this repository. The application no longer depends on a file path from the original developer's computer.

## How to play

1. Start the application and choose **Start Game**.
2. Enter a player name and a positive number of rounds.
3. Select Rock, Paper or Scissors for each round.
4. The computer randomly selects its move.
5. The game updates the score and displays the final result immediately after the last round.
6. Choose **Play Again** to start a fresh game or **Exit** to close the application.

Rules:

- Rock beats Scissors.
- Scissors beats Paper.
- Paper beats Rock.

## Project structure

```text
rock-paper-scissors/
├── rock_paper_sizzor.py
├── requirements.txt
├── .gitignore
└── README.md
```

## Current limitations

- The computer uses random choices; it does not adapt to a player's strategy.
- The interface uses fixed-position wxPython controls and may need layout improvements on different display sizes.
- Text-to-speech voice availability depends on the operating system.
- Music playback requires a local audio file and optional pygame installation.

## Future improvements

- Replace fixed-position controls with responsive wxPython sizers.
- Add automated unit tests for the winner/loser/draw rules and round management.
- Separate game logic from GUI code.
- Add a settings screen for optional audio.
- Package a standalone desktop installer.

## License

No license file is currently present. Add a license before inviting others to reuse or redistribute the project.
