def find_single(str):
    obj = {}
    for i in range(len(str)):
        if obj.get(str[i]) == True :  
            obj[str[i]] += 1
        else:
            obj[str[i]] = 1

    for key, value in obj.items() : 
        if value == 1:
            return key
    
    return -1


print(find_single("nanas"))
print(find_single("kasur ini rusak"))