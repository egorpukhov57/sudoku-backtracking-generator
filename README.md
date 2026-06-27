# Sudoku Generator & Solver

A pure Python implementation of a Sudoku puzzle generator and solver. The project uses a backtracking algorithm to generate valid boards and safely remove numbers while ensuring every puzzle has strictly **one unique solution**.

## Features

- **6 Difficulty Levels**: From "The Easiest" for beginners to "Extremal" (with only 17-19 clues left on the board).
- **Guaranteed Unique Solution**: Advanced solver validation ensures no puzzle has multiple valid solutions.
- **Dynamic Grid Generation**: Uses random shuffling of candidates so every single game is completely unique.
- **Zero Dependencies**: Built entirely with Python's standard libraries.

## How It Works

1. **Generation**: The algorithm fills an empty 9x9 grid with valid numbers using randomized backtracking.
2. **Difficulty Assessment**: Based on the user's input, the script calculates the target number of cells to clear.
3. **Smart Carving**: Coordinates are shuffled, and numbers are removed one by one. Before keeping a cell empty, the algorithm runs a check to guarantee the puzzle hasn't branched into multiple solutions. If it did, the change is reverted.
