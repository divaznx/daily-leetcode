def twoSum(num, target):
    for i in range(len(num)):
        for j in range(i+1, len(num)):
            if num[i]+num[j]==target:
                return [i,j]
            
print(twoSum([3,4,5,6], 9))