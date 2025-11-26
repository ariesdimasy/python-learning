def multidimension_one(n):
    arr = []
    count = 1
    for i in range(n):
        row = []
        for j in range(n):
            row.append(count)
            count += 1
        arr.append(row)
    return arr

print(multidimension_one(5))
print(multidimension_one(6))

def multidimension_two(n):
    arr = []
    count = n * n 
    for i in range(n):
        row = []
        for j in range(n):
            row.append(count)
            count -= 1
        arr.append(row)
    return arr

print(multidimension_two(4))
print(multidimension_two(5))


