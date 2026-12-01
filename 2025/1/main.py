initial, zeros, zeros2 = 50, 0, 0

with open("1/input.txt") as f:
# with open("1/test.txt") as f:
    for i in f:
        c1 = int(i[1:-1]) // 100
        c2 = int(i[1:-1]) % 100
        zeros2 += c1
        if i[0] == "L":
            initial -= c2
            if initial < 0 and (initial + c2)!= 0: zeros2 += 1 
        if i[0] == "R":
            initial += c2
            if initial > 100 and (initial - c2)!= 0: zeros2 += 1 
        initial = initial % 100
        if initial == 0:
            zeros +=1
            zeros2 +=1
       
print("Passowrd 1: " + str(zeros))
print("Passowrd 2: " + str(zeros2))