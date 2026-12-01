# Mystery Island: The Lost Lighthouse

A beginner-friendly command-line adventure game written in Python using only the standard library.

## Story

After a storm, you wake up stranded on Mystery Island. Find a rope and a lantern, cross the Old Bridge, reach the Lighthouse, and light the beacon so a rescue boat can find you.

## Features

- Five locations: Beach, Jungle, Cave, Old Bridge, Lighthouse
- Player name, energy, location, and inventory tracking
- Energy starts at 5; each successful move costs 1 energy
- Rope and lantern can each be collected only once
- Rope is required to cross to the Old Bridge and Lighthouse
- Lantern is required to light the beacon
- Resting once in the Cave restores up to 2 energy, making the journey manageable
- Invalid choices and impossible moves are handled safely
- Win, lose, quit, and replay options
- Automated tests using Python's `unittest`

## Requirements

Python 3.10 or newer. No external packages are required.

## Run the game

From the project folder:

```bash
python3 main.py
```

## Run tests

```bash
python3 -m unittest discover -s tests -v
```

## Project structure

```text
mystery_island_submission/
├── game.py
├── main.py
├── README.md
├── .gitignore
└── tests/
    └── test_game.py
```
