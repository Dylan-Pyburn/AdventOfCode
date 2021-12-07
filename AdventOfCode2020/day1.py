with open('input1.txt') as f:
    lines = f.readlines()

nums = [ int(line.strip()) for line in lines ]

result = -1
for num in nums:
    difference = 2020 - num
    if difference in nums:
        if num * difference > result:
            result = num * difference

print(result)

result = -1
for i in range(len(nums)-2):
    for j in range(i+1, len(nums)-1):
        for k in range(j+1, len(nums)):
            num1, num2, num3 = nums[i], nums[j], nums[k]

            if num1+num2+num3 == 2020:
                balance = num1*num2*num3
                if balance > result:
                    result = balance
print(result)