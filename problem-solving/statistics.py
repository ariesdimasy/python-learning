def maxNumber(nums):
    maxNum = nums[0]

    for item in nums:
        if item > maxNum:
            maxNum = item
    
    return maxNum

def minNumber(nums):
    minNum = nums[0]

    for item in nums:
        if item < minNum:
            minNum = item 
    
    return minNum

print(maxNumber([2,5,1,6,20,4,3]))
print(maxNumber([2,90,1,6,20,4,3]))

print(minNumber([2,5,1,6,20,4,3]))
print(minNumber([2,90,1,6,20,4,3]))