# 静了个静

静了个静 is a Python pygame tile-matching puzzle game inspired by 羊了个羊.

The goal is to clear the board by selecting matching fruit tiles. Level 1 introduces the basic rules, while Level 2 adds more fruit types, layered blocking, limited hints, and solver-approved level generation.

## Project Overview

This project is built with Python and pygame. It uses simple rectangular fruit tiles instead of image assets, which keeps the code easier to understand and modify.

The game includes:

- A start screen with controls
- Two playable levels
- Layered tile blocking
- A bottom slot/inventory area
- Match-3 tile removal
- Game over and win states
- Rule-based analysis and hint tools
- A simple solver checker for Level 2

## Gameplay Rules

- Click available tiles to move them into the slot area at the bottom.
- A tile is available only if no higher tile is covering it.
- When 3 tiles of the same fruit are in the slot, they are removed.
- If the slot goes over 7 tiles, the game is over.
- Clear all board tiles and slot tiles to win the level.

## Controls

- `SPACE` = Start the game
- `R` = Restart from Level 1
- `N` = Go to Level 2 after clearing Level 1
- `A` = Analyze the current board in the terminal
- `H` = Show an AI hint
- `S` = Run the solver test on the current board

## Levels

### Level 1

Level 1 is the beginner level.

- 4 fruit types
- 24 tiles total
- 2 tile layers
- Smaller and easier layout

Fruits:

- watermelon
- strawberry
- blueberry
- lychee

### Level 2

Level 2 is harder and more strategic.

- 7 fruit types
- 60 tiles total
- More layered tile placement
- Solver-approved generation
- Limited AI hints

Fruits:

- watermelon
- strawberry
- blueberry
- lychee
- mango
- grape
- pineapple

## AI Features

The AI tools in this project are rule-based. They are not machine learning models. They look at the current board, slot contents, and game rules to print useful information or suggest a move.

- `A` = Analyze current board
  - Prints the current level, tiles left, slot contents, available tiles, possible matches, and game-over risk.

- `H` = AI hint
  - Suggests a fruit to pick next.
  - In Level 2, it can follow the solver-approved solution path when possible.
  - Hints are limited per level.

- `S` = Solver test
  - Simulates the current board in the terminal.
  - Prints whether the current state is probably solvable by the rule-based solver.

- Level 2 solver-approved generation
  - Before Level 2 starts, the game generates a board and checks it with the solver.
  - If the solver cannot solve it, the game tries another generated board.

## Hint Limits

- Level 1 has 2 hints.
- Level 2 has 5 hints.

Pressing `H` multiple times without changing the board does not waste extra hints.

## File Structure

- `main.py`
  - Main pygame loop, game state, input handling, drawing, scoring, slots, and win/game-over states.

- `tile.py`
  - The `Tile` class, including drawing, clicking, overlap detection, and z-order support.

- `levels.py`
  - Level generation, Level 2 fruit order, solver checker, and solver-approved Level 2 generation.

- `ai.py`
  - Board analysis and AI hint functions.

## How to Run

Install pygame:

```bash
pip install pygame
```

Run the game:

```bash
python main.py
```

If you use a virtual environment, activate it before installing pygame and running the game.

## Development Process

This was my first Python game project. I built the game step by step while learning pygame, game state management, tile logic, and simple rule-based AI.

I used AI coding tools to help generate, debug, and refactor parts of the code. I also tested the game, adjusted the rules and layouts, fixed bugs, and organized the project into multiple files.

## What I Learned

As a first-year CS student, this project helped me practice:

- Using pygame to build an interactive game
- Organizing code into multiple files
- Working with lists, dictionaries, functions, and classes
- Managing game states like start, playing, win, and game over
- Detecting mouse clicks and keyboard input
- Implementing layered objects with z-order
- Designing simple rule-based AI helpers
- Testing level generation with a solver
- Refactoring code without rewriting the whole project

This project shows how a game can grow step by step: first with basic gameplay, then levels, then helper tools, then cleaner file organization.
