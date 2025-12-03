def invalid1(x):
    if len(x) % 2 == 1: return 0
    midpoint = len(x) // 2
    if x[0:midpoint] == x[midpoint:len(x)]: return int(x)
    return 0

def invalid2(x):
    
    midpoint = len(x) // 2
    # print("1: ",x[0:midpoint])
    # print("2: ",x[midpoint:len(x)])
    # if x[0:midpoint] == x[midpoint:len(x)]:
    #     # print(x) 
    #     return int(x)
    s = 0
    def wordsplit(jj):
        # print(len(x))
        # print("jj:",jj)
        if len(x) % jj != 0: return False
        else:
            n = len(x)//jj
            # print("n:",n)
            # print("l:",len(x)-jj)
        for jjj in range(jj,len(x),jj):
            # print("1:",x[0:n])
            # print("2:",x[jjj:jj+n])
            if x[0:jj] != x[jjj:jjj+jj]: return False
        return True
        
    for j in range(1,len(x)//2+1):
        if wordsplit(j):
            s = int(x)
            # print("j:",j," s:",s)
            # return int(x)
    # print("len", len(x))
    return s

def function(x):
    x1=int(x[0]) 
    x2=int(x[1]) 
    s = 0
    for i in range(x1,(x2+1)):
        # print(i)
        s +=invalid2(str(i))
    return s

result = 0
# with open("2/test.txt") as file:
with open("2/input.txt") as file:
    for line in file:
        ids = line.split(",")
        for id in ids:
            # print(id)
            x = id.split("-")
            result += function(x)
            
print("Result: ",result)
# for i in range(1,10,2):
    # print(i)
# for i in range(2121212118,2121212124+1):
#     print(invalid2(str(i)))
# print(invalid2("121212121212"))
# a="123"
# print(a[0:2])