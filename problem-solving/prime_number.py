def prime_number(input):
    i = 2
    while (i < input):
        if input % i == 0 :
            return False
        i=i+1
    return True

print(prime_number(2))
print(prime_number(10))
print(prime_number(11))