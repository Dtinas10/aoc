# solver.py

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

def count_splits(grid):
    R = len(grid)
    C = len(grid[0]) if R > 0 else 0

    sr, sc = find_start(grid)

    beams = {(sr, sc)}   # posições atuais das cabeças dos feixes
    splits = 0

    while beams:
        next_beams = set()
        for (r, c) in beams:
            nr = r + 1
            nc = c

            # Se sair do mapa → feixe termina
            if nr >= R:
                continue

            cell = grid[nr][nc]

            if cell == '^':
                # Encontrou um splitter
                splits += 1
                left = (nr, nc - 1)
                right = (nr, nc + 1)

                if 0 <= left[1] < C:
                    next_beams.add(left)
                if 0 <= right[1] < C:
                    next_beams.add(right)

            else:
                # Avança normalmente
                next_beams.add((nr, nc))

        beams = next_beams

    return splits

if __name__ == "__main__":
    grid = read_grid("7/input.txt")
    result = count_splits(grid)
    print(result)
