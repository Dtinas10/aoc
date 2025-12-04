
def convert(line):
    return list(line)



def cup(m,n,x,y):
    control = True
    for i in range(n):
        if m[y-i][x] != '@':
            return False
        # print(m[i][x])
    # print(y-n-1)
    # print(x)
    # print(m[y-n][x])
    if m[y-n][x] == '@': return False
    if m[(y+1)%(len(m)-y)][x] == '@': return False
    # m[y][x] = 'X'
    # print(m)
    return control

def cdown(m,n,x,y):
    for i in range(n):
        if m[(y+i)%(len(m)-y)][x] != '@':
            return False
        # print(m[i][x])
    # print(y+n+1)
    # print(x)
    # print(m[y+n+1][x])
    if m[(y+n)%(len(m)-y)][x] == '@': return False
    if m[y-1][x] == '@': return False
    # m[y][x] = 'X'
    # print(m)
    return True

def cright(m,n,x,y):
    for i in range(n):
        if m[y][(x+i)%(len(m[0])-x)] != '@':
            return False
    if m[y][(x+n)%(len(m[0])-x)] == '@': return False
    if m[y][x-1] == '@': return False
    return True

def cleft(m,n,x,y):
    for i in range(n):
        if m[y][x-i] != '@':
            return False
    if m[y][x-n] == '@': return False
    if m[y][(x+1)%(len(m[0])-x)] == '@': return False
    return True

def cupr(m,n,x,y):
    for i in range(n):
        if m[y-i][(x+i%(len(m[0])-x))] != '@':
            return False
    if m[y-n][(x+n)%(len(m[0])-x)] == '@': return False
    if m[(y+1)%(len(m)-y)][x-1] == '@': return False
    return True

def cupl(m,n,x,y):
    for i in range(n):
        if m[y-i][x-i] != '@':
            return False
    if m[y-n][x-n] == '@': return False
    if m[(y+1)%(len(m)-y)][(x+1)%(len(m[0])-x)] == '@': return False
    return True
def cdownl(m,n,x,y):
    for i in range(n):
        if m[(y+i)%(len(m)-y)][x-i] != '@':
            return False
    if m[(y+n)%(len(m)-y)][x-n] == '@': return False
    if m[y-1][(x+1)%(len(m[0])-x)] == '@': return False
    return True
def cdownr(m,n,x,y):
    for i in range(n):
        if m[(y+i)%(len(m)-y)][(x+i)%(len(m[0])-x)] != '@':
            return False
    if m[(y+n)%(len(m)-y)][(x+n)%(len(m[0])-x)] == '@': return False
    if m[y-1][x-1] == '@': return False
    return True


# matrix[line][column]


def f(m,n,m2):
    r = 0
    for x in range(len(m[0])):
        for y in range(len(m)):
            if cup(m,n,x,y): 
                r += 1
                m2[y][x] = " u"
            elif cdown(m,n,x,y):
                r += 1
                m2[y][x] = " d"
            elif cright(m,n,x,y):
                r += 1
                m2[y][x] = " r"
            elif cleft(m,n,x,y):
                r += 1
                m2[y][x] = " l"
            elif cupr(m,n,x,y):
                r += 1
                m2[y][x] = "ur"
            elif cupl(m,n,x,y):
                r += 1
                m2[y][x] = "ul"
            elif cdownr(m,n,x,y):
                r += 1
                m2[y][x] = "dr"
            elif cdownl(m,n,x,y):
                r += 1
                m2[y][x] = "dl"
            else: m2[y][x] = m[y][x] + " "
    return r,m2




# global m2
def main(name_file,n):
    m = []
    r = 0
    with open(name_file) as file:
        for line in file:
            m.append(convert(line.replace("\n","")))
    m2 = m
    # print(m2)            
    r,m2 = f(m,n,m2)
    print(m2)   
    print(r)
    # print(m[9][0])

# name_file = "4/input.txt"   
n = 4
name_file = "4/test.txt"   
main(name_file,n)