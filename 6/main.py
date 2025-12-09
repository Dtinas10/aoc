def f(lines):
    r = 0
    for idx in range(len(lines[0])):
        if lines[len(lines)-1][idx] == '+':
                r2 = 0
        elif lines[len(lines)-1][idx] == '*':
                r2 = 1
        for l in range(len(lines)-1):
            if lines[len(lines)-1][idx] == '+':
                r2 += int(str(lines[l][idx]))
            elif lines[len(lines)-1][idx] == '*':
                # print("-------")
                # print(r2)
                # print(int(str(lines[l][idx])))
                r2 *= int(str(lines[l][idx]))
                # print(r2)
        r += r2 
    return r   

def f2(lines):
    H = len(lines)
    W = max(len(row) for row in lines)
    rows = [row.rstrip("\n").ljust(W) for row in lines]

    total = 0

    def process_block(c0, c1):
        nonlocal total
        if c0 > c1:
            return

        op = None
        nums = []

        for j in range(c0, c1 + 1):
            digits = "".join(
                rows[i][j] for i in range(H - 1) if rows[i][j].isdigit()
            )
            if digits:
                nums.append(int(digits))
            if rows[H - 1][j] in "+*":
                op = rows[H - 1][j]


        if op == "+":
            val = sum(nums)
        else:  
            val = 1
            for x in nums:
                val *= x

        total += val

    start = 0
    for j in range(W + 1):  
        if j == W or all(rows[i][j] == " " for i in range(H)):
            process_block(start, j - 1)
            start = j + 1

    return total




def main(filename):
    lines_split = []
    for line in open(filename):
        lines_split.append(line.split())
    total1 = f(lines_split)

    lines_raw = [line.rstrip("\n") for line in open(filename)]
    total2 = f2(lines_raw)

    print("Part 1:", total1)
    print("Part 2:", total2)



filename = "6/test.txt"
filename = "6/input.txt"
main(filename)
