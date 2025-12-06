
def parse(data):
    data = [d.split() for d in data]
    nums = [[int(i) for i in d] for d in data[:-1]]
    nums = [[line[i] for line in nums] for i in range(len(data[0]))]
    return nums, data[-1]

#====================================================================

def part1(data):
    data, symbols = parse(data)    
    
    ans = 0
    for i in range(len(symbols)):
       
        if symbols[i] == '+':
            total = 0
            for num in data[i]:
                total += num
        else:
            total = 1
            for num in data[i]:
                total *= num

        ans += total

    return ans

#--------------------------------------------------------------------

def parse2(data):
    longest = max(len(line) for line in data)
    for i in range(len(data)):
        while len(data[i]) < longest:
            data[i] += ' '

    return data[:-1], data[-1]

def calculate(nums, op):
    if op == '+':
        return sum(nums)
    else:
        ans = 1
        for num in nums:
            ans *= num
        return ans

def part2(data):
    data, ops = parse2(data)

    op_cols = []
    for i in range(len(ops)):
        if ops[i] in ['+','*']:
            op_cols.append(i)

    total = 0
    col = len(data[0])-1
    while col >= 0:
        nums = []
        while not col+1 in op_cols:
            num = [row[col] for row in data]
            nums.append(int(''.join(num)))
            col -= 1

        total += calculate(nums, ops[col+1])
        col -= 1
    
    return total

        





