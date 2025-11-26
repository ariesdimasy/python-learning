def stair(n):
    i = 0
    while (i < n):
        str = ""
        j = 0
        while(j < n):
            str = str + "*"
            j = j + 1
        print(str)
        i = i +1

stair(5)