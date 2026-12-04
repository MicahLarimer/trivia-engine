# Trivia Engine

A Python-based command-line trivia application supporting single-player and pass-and-play multiplayer gameplay.

## Project Overview

Trivia Engine is a command-line application that allows players to compete across multiple trivia categories and difficulty levels. Players answer randomized multiple-choice questions, earn points based on question difficulty, and track their performance through persistent player statistics and a leaderboard.

The project was built to demonstrate object-oriented programming, modular application design, data persistence, input validation, and automated testing in Python.

## Features

- Single-player and multiplayer gameplay
- Multiple trivia categories
- Selectable difficulty levels: Easy, Medium, and Hard
- Randomized question selection
- Multiple-choice questions
- Difficulty-based scoring system
- Persistent player profiles and statistics
- Game history tracking
- Leaderboard displaying player performance
- Input validation and error handling
- Automated unit testing

## Technologies

- **Python** – Application development
- **JSON** – Persistent data storage
- **Git and GitHub** – Version control
- **unittest** – Automated testing

## Project Structure

```text
trivia_engine/
│
├── data/
│   ├── players.json
│   └── game_history.json
│
├── main.py
├── game.py
├── menu.py
├── player.py
├── questions.py
├── scoring.py
├── storage.py
│
├── test_questions.py
├── test_scoring.py
├── test_storage.py
│
├── .gitignore
└── README.md
```

### Module Responsibilities

- `main.py` – Application entry point and menu navigation.
- `game.py` – Game flow, player turns, scoring, and winner determination.
- `menu.py` – User interaction, player selection, and leaderboard display.
- `player.py` – Player objects and performance statistics.
- `questions.py` – Question bank and question filtering.
- `scoring.py` – Difficulty-based scoring calculations.
- `storage.py` – Saving and loading player profiles and game history.

## Getting Started

### Requirements

- Python 3

### Running the Application

Clone the repository:

```bash
git clone https://github.com/MicahLarimer/trivia-engine.git
```

Navigate into the project directory:

```bash
cd trivia-engine
```

Run the application:

```bash
python3 main.py
```

## Running Tests

The project includes automated unit tests covering question filtering, scoring calculations, and data persistence.

Run the complete test suite:

```bash
python3 -m unittest discover -v
```

**Current test coverage:** 14 passing tests across three test modules.

## Project Status

The core application is implemented and functional. The project has passed its current automated test suite, with further refinement and documentation improvements forming part of the final portfolio preparation.

## Future Improvements

- Expand the question bank.
- Introduce additional game modes.
- Improve terminal presentation and user experience.
- Expand automated test coverage.
