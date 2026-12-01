# solver_part2.py

def read_grid(filename="input.txt"):
    with open(filename, "r") as f:
        lines = [list(line.rstrip("\n")) for line in f]
    return lines

def find_start(grid):
    for r, row in enumerate(grid):
        for c, ch in enumerate(row):
            if ch == 'S':
                return r, c
    raise ValueError("Start 'S' not found in input")

def count_timelines(grid):
    R = len(grid)
    C = len(grid[0]) if R > 0 else 0

    sr, sc = find_start(grid)

    # active: dict mapping (r,c) -> number of timelines currently at that cell
    active = {(sr, sc): 1}
    finished = 0  # timelines that left the manifold

    while active:
        next_active = {}
        for (r, c), n in active.items():
            nr = r + 1
            nc = c

            # if leaving grid -> those timelines finish
            if nr >= R:
                finished += n
                continue

            cell_below = grid[nr][nc]

            if cell_below == '^':
                # particle "branches": in many-worlds both left and right are taken
                left_c = nc - 1
                right_c = nc + 1

                if 0 <= left_c < C:
                    next_active[(nr, left_c)] = next_active.get((nr, left_c), 0) + n
                # if left is out of bounds, those timelines vanish (no addition)

                if 0 <= right_c < C:
                    next_active[(nr, right_c)] = next_active.get((nr, right_c), 0) + n
                # if right out of bounds, those timelines vanish
            else:
                # continues straight down
                next_active[(nr, nc)] = next_active.get((nr, nc), 0) + n

        active = next_active

    return finished

if __name__ == "__main__":
    grid = read_grid("7/input.txt")
    result = count_timelines(grid)
    print(result)
