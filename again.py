import curses
from curses import wrapper
import time
import queue

maze = [
    ["#", "#", "#", "#", "#", "#", "#", "O", "#"],
    ["#", " ", " ", " ", " ", " ", " ", " ", "#"],
    ["#", " ", "#", "#", " ", "#", "#", " ", "#"],
    ["#", " ", "#", " ", " ", " ", "#", " ", "#"],
    ["#", " ", "#", " ", "#", " ", "#", " ", "#"],
    ["#", " ", "#", " ", "#", " ", "#", " ", "#"],
    ["#", " ", "#", " ", "#", " ", "#", "#", "#"],
    ["#", " ", " ", " ", " ", " ", " ", " ", "#"],
    ["#", "#", "#", "#", "#", "#", "#", "X", "#"]
]

def print_maze(stdscr, maze, path = []):
    RED = curses.color_pair(1)
    GREEN = curses.color_pair(2)
    for i, row in enumerate(maze):
        for j, value in enumerate(row):
            if (i, j) in path:
                stdscr.addstr(i, j*4 , '>', GREEN)
            else:
                stdscr.addstr(i, j*4 , value, RED)


def find_start(maze, start):
    for i, row in enumerate(maze):
        for j, value in enumerate(row):
            if value == start:
                return i, j

def find_path(stdscr, maze):
    START = 'O'
    END = 'X'
    start_pos = find_start(maze , START)

    q = queue.Queue()
    q.put((start_pos, [start_pos]))

    visited = set()

    while not q.empty():
        curr_pos, path = q.get()
        row,col = curr_pos

        stdscr.clear()
        print_maze(stdscr, maze, path)
        time.sleep(0.1)
        stdscr.refresh()

        if maze[row][col] == END:
            return path

        neighbors = find_neighbors(maze, row, col)

        for neighbor in neighbors:
            r, c = neighbor

            if neighbor in visited:
                continue
            if maze[r][c] == '#':
                continue

            new_path = path + [neighbor]
            q.put((neighbor, new_path))
            visited.add(neighbor)


def find_neighbors(maze, row, col):

    neighbors = []

    directions = [
        (-1, 0),   # UP
        (1, 0),    # DOWN
        (0, -1),   # LEFT
        (0, 1),    # RIGHT
        (-1, -1),  # UP-LEFT
        (-1, 1),   # UP-RIGHT
        (1, -1),   # DOWN-LEFT
        (1, 1),    # DOWN-RIGHT
    ]

    for dr, dc in directions:
        r, c = row + dr, col + dc
        if 0 <= r < len(maze) and 0 <= c < len(maze[0]):
            neighbors.append((r, c))

    return neighbors

def main(stdscr):
    curses.init_pair(1, curses.COLOR_RED, curses.COLOR_BLACK)
    curses.init_pair(2, curses.COLOR_GREEN, curses.COLOR_BLACK)

    find_path(stdscr,maze)
    stdscr.getkey()


wrapper(main)