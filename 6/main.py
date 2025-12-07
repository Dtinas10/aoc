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
    r = 0
    for idx in range(len(lines[0])):
        if lines[len(lines)-1][idx] == '+':
                r2 = 0
        elif lines[len(lines)-1][idx] == '*':
                r2 = 1


        num = ""
        
        max = -1
        for l in range(len(lines)-1):
            if len(lines[l][idx]) > max:
                max = len(lines[l][idx])
                
        for m in range(max):
            for l in range(len(lines)-1):
                if len(lines[l][idx]) > m: 
                    num+=(lines[l][idx][m])
        print("-----")
        print(num)
        if lines[len(lines)-1][idx] == '+':
            r2 += int(str(num))
        elif lines[len(lines)-1][idx] == '*':
            r2 *= int(str(num))
        print(r2)
        r += r2 
    return r   





def main(filename):
    total, total2 = 0,0
    lines = []
    for  line in open(filename):
        lines.append(line.split())

    total = f(lines)
    total2 = f2(lines)

    print(total)
    print(total2)


print("TEST: ")
main("6/test.txt")

print("INPUT: ")
# main("6/input.txt")