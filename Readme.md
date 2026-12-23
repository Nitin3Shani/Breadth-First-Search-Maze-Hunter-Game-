# Maze Pathfinder Visualizer

A terminal program that solves a maze using **Breadth-First Search (BFS)** and animates the search with Python's `curses` library.

## Features

- Animates each path as BFS explores it
- Finds the shortest path from start to exit
- Shows the maze in blue and the current path in red

## Requirements

- Python 3
- `curses` (included with Python on Linux and macOS)

On Windows, install it first:

```bash
pip install windows-curses
```

## Usage

```bash
git clone https://github.com/<username>/<repo>.git
cd <repo>
python main.py
```

When the search finishes, press any key to exit.

## Maze Symbols

| Symbol | Meaning |
|--------|---------|
| `O` | Start |
| `X` (in the maze) | Exit |
| `#` | Wall |
| space | Open cell |
| red `X` | Path being explored |

## How It Works

1. Find the start cell `O`.
2. Add it to a queue along with its path.
3. Take the next cell from the queue and draw its path.
4. If it is the exit, stop.
5. Otherwise, add its unvisited, non-wall neighbors (up, down, left, right) to the queue.

BFS explores cells in order of distance from the start, so the first path to reach the exit is a shortest one.

## Customization

- Edit the `maze` list to create your own layout. Keep one `O`, one `X` and rows of equal length.
- Change `time.sleep(0.1)` to speed up or slow down the animation.
- Make sure your terminal window is large enough to fit the maze.