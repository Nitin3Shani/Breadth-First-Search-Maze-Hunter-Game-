import curses
from curses import wrapper
import time
import queue

# Larger maze: 15 rows x 20 cols
maze = [
    list("####################"),
    list("#O   #        #    #"),
    list("# ## # ###### # ## #"),
    list("# #  #      # #  # #"),
    list("# # ###### ## ## # #"),
    list("# #        #    # # "),
    list("# ######## # #### # "),
    list("#          # #    # "),
    list("########## # # #### "),
    list("#        # # #    # "),
    list("# ###### # # #### # "),
    list("# #      #      # # "),
    list("# # ############## #"),
    list("#                  X"),
    list("####################"),
]

# Fix ragged rows so every row is same length (pad with '#')
WIDTH = max(len(row) for row in maze)
for row in maze:
    while len(row) < WIDTH:
        row.append("#")


def print_maze(stdscr, maze, path=None, visited=None):
    path = path or []
    visited = visited or set()

    RED = curses.color_pair(1)     # walls
    GREEN = curses.color_pair(2)   # straight-move path
    YELLOW = curses.color_pair(3)  # diagonal-move path
    BLUE = curses.color_pair(4)    # visited (explored, not on path)
    CYAN = curses.color_pair(5)    # start / end markers

    max_y, max_x = stdscr.getmaxyx()

    def safe_addstr(y, x, ch, attr):
        if y >= max_y or x >= max_x:
            return
        try:
            stdscr.addstr(y, x, ch, attr)
        except curses.error:
            # Writing to the terminal's last cell (bottom-right corner)
            # can raise this even when in-bounds; safe to ignore.
            pass

    for i, row in enumerate(maze):
        for j, value in enumerate(row):
            pos = (i, j)
            x = j * 2

            if pos in path_diag_set:
                safe_addstr(i, x, ">", YELLOW)
            elif pos in path:
                safe_addstr(i, x, ">", GREEN)
            elif pos in visited:
                safe_addstr(i, x, ".", BLUE)
            elif value in ("O", "X"):
                safe_addstr(i, x, value, CYAN)
            else:
                safe_addstr(i, x, value, RED)


def find_start(maze, target):
    for i, row in enumerate(maze):
        for j, value in enumerate(row):
            if value == target:
                return i, j
    return None


# 8 directions: 4 cardinal + 4 diagonal
DIRECTIONS = [
    (-1, 0), (1, 0), (0, -1), (0, 1),        # cardinal
    (-1, -1), (-1, 1), (1, -1), (1, 1),      # diagonal
]


def is_diagonal(a, b):
    dr = abs(a[0] - b[0])
    dc = abs(a[1] - b[1])
    return dr == 1 and dc == 1


def find_neighbors(maze, row, col, allow_corner_cutting=False):
    neighbors = []
    rows, cols = len(maze), len(maze[0])

    for dr, dc in DIRECTIONS:
        r, c = row + dr, col + dc

        if not (0 <= r < rows and 0 <= c < cols):
            continue
        if maze[r][c] == "#":
            continue

        # Prevent cutting diagonally through a wall corner:
        # for a diagonal move (dr, dc) both both, both adjacent
        # cardinal cells must be open, or we skip it.
        if dr != 0 and dc != 0 and not allow_corner_cutting:
            if maze[row + dr][col] == "#" or maze[row][col + dc] == "#":
                continue

        neighbors.append((r, c))

    return neighbors


path_diag_set = set()  # tracks which path segments were diagonal, for coloring


def reconstruct_diagonal_segments(path):
    """Mark which cells in the final path were reached via diagonal move."""
    diag = set()
    for i in range(1, len(path)):
        if is_diagonal(path[i - 1], path[i]):
            diag.add(path[i])
    return diag


def find_path(stdscr, maze, allow_corner_cutting=False, animate=True, delay=0.05):
    global path_diag_set

    START, END = "O", "X"
    start_pos = find_start(maze, START)
    end_pos = find_start(maze, END)

    q = queue.Queue()
    q.put((start_pos, [start_pos]))
    visited = {start_pos}

    while not q.empty():
        curr_pos, path = q.get()
        row, col = curr_pos

        if animate:
            stdscr.clear()
            print_maze(stdscr, maze, path=path, visited=visited)
            stdscr.refresh()
            time.sleep(delay)

        if curr_pos == end_pos:
            path_diag_set = reconstruct_diagonal_segments(path)
            stdscr.clear()
            print_maze(stdscr, maze, path=path, visited=visited)
            stdscr.refresh()
            return path

        for neighbor in find_neighbors(maze, row, col, allow_corner_cutting):
            if neighbor in visited:
                continue
            visited.add(neighbor)
            q.put((neighbor, path + [neighbor]))

    return None  # no path found


def main(stdscr):
    curses.curs_set(0)
    curses.start_color()
    curses.init_pair(1, curses.COLOR_RED, curses.COLOR_BLACK)      # walls
    curses.init_pair(2, curses.COLOR_GREEN, curses.COLOR_BLACK)    # straight path
    curses.init_pair(3, curses.COLOR_YELLOW, curses.COLOR_BLACK)   # diagonal path
    curses.init_pair(4, curses.COLOR_BLUE, curses.COLOR_BLACK)     # visited
    curses.init_pair(5, curses.COLOR_CYAN, curses.COLOR_BLACK)     # start/end

    # allow_corner_cutting=True -> diagonal moves are allowed even when
    # both flanking cardinal cells are walls (looser movement).
    # This maze has no valid path if corner cutting is disabled, so
    # keep this True unless you redesign the maze with wider junctions.
    result = find_path(stdscr, maze, allow_corner_cutting=True, animate=True, delay=0.03)

    max_y, _ = stdscr.getmaxyx()
    msg_row = min(len(maze) + 1, max_y - 1)
    try:
        stdscr.addstr(msg_row, 0,
                      "\nPath found! Press any key to exit." if result else "No path found. Press any key to exit.")
    except curses.error:
        pass
    stdscr.refresh()
    stdscr.getkey()


if __name__ == "__main__":
    wrapper(main)