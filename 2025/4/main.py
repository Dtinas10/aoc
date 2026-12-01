def neighbors(m, x, y):
    h = len(m)
    w = len(m[0])
    count = 0
    for dy in [-1, 0, 1]:
        for dx in [-1, 0, 1]:
            if dx == 0 and dy == 0:
                continue
            ny, nx = y + dy, x + dx
            if 0 <= ny < h and 0 <= nx < w:
                if m[ny][nx] == '@':
                    count += 1
    return count

def main(filename):
    grid = [list(line.strip()) for line in open(filename)]
    total = 0

    for y in range(len(grid)):
        for x in range(len(grid[0])):
            if grid[y][x] == '@':
                if neighbors(grid, x, y) < 4:
                    total += 1

    print(total)


def main2(filename):
    grid = [list(line.strip()) for line in open(filename)]
    total = 0
    r = -1
    while r!= 0:
        r = 0
        for y in range(len(grid)):
            for x in range(len(grid[0])):
                if grid[y][x] == '@':
                    if neighbors(grid, x, y) < 4:
                        r += 1
                        grid[y][x] = '.'
        total += r 

    print(total)


main("4/input.txt")
main2("4/input.txt")