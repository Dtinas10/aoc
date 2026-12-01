import timeit

def f2(x,n,p1): # find the biggest number bettwen the positions [p1,n].
    max = -1
    p = -1
    for i in range(p1,len(x)-n+1):
        x1 = int(x[i]) 
        if x1 > max and n + p1 <= len(x):
            max = x1
            p = i
    return max,p 

def sum(v,nv): # sum: a_1*10^nv + a_2 *10^(nv-1) + ... a_nv
    r = 0
    for rr in range(nv):
        r += v[rr][0]*10**(nv-rr-1) 
    return r

def function2(x,nv):
    v = []
    v.append(f2(x,nv,0))
    for i in range(1,nv):
        v.append(f2(x,nv-i,v[i-1][1]+1))
    return sum(v,nv)

def main(name_file,nv):
    result = 0
    with open(name_file) as file:
        for line in file:
            result += function2(line.replace("\n", ""),nv)
    return result

nv = 2    #number of digits
name_file = "3/input.txt"        
# name_file = "3/test.txt"        
print("Result: ",main(name_file,nv))
print("Time needed: ", timeit.timeit(lambda: main(name_file,nv), number=1), "seconds")