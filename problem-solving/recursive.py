def totalMultiply(num):
    
    if num > 1:
        return num * totalMultiply(num-1)
    else:
        return 1

# print(totalMultiply(4))
# print(totalMultiply(5))

myName = "dimas"