def f(products,intervals):
    r = 0
    for product in products:
        for interval in intervals:
            if (int(product) >= int(str(interval[0]))) and (int(product) <= int(str(interval[1]))):
                r += 1 
                break
    return r   


def f2(intervals):
    intervals = [(int(a), int(b)) for a, b in intervals]
    
    intervals.sort()

    merged = []
    start, end = intervals[0]

    for a, b in intervals[1:]:
        if a <= end + 1:  
            end = max(end, b)
        else:
            merged.append((start, end))
            start, end = a, b

    merged.append((start, end))

    total = 0
    for s, e in merged:
        total += e - s + 1

    return total



def main(filename):
    total, total2 = 0,0
    intervals = []
    products = []

    for  line in open(filename):
        l=line.replace('\n',"")
        value = l.split("-")
        if len(value) > 1:
            intervals.append(value)        
        else:
            products.append(str(l))        
    products.pop(0)

    total = f(products,intervals)
    total2 = f2(intervals)

    # print(intervals)
    # print(products)
    print(total)
    print(total2)



main("5/input.txt")
# main("5/test.txt")