def parse(data):
    pass

def get_joltage(bank:str, num_batteries:int) -> int:
    # -1 is a dummy index so that the very first check has a 
    # "previous battery" to start from
    batteries = [-1]

    for b in range(1,num_batteries+1):
        batteries.append(batteries[b-1]+1)

        # check from the battery right after the previously saved one,
        # until the last index such that there will be room for the
        # remaining batteries afterwards
        for i in range(batteries[b], len(bank) - num_batteries + b):
            if bank[i] > bank[batteries[b]]:
                batteries[b] = i

    on_batteries = [bank[i] for i in batteries[1:]]
    return int(''.join(on_batteries))

#====================================================================

def part1(data):
    total = 0

    for bank in data:
        total += get_joltage(bank, 2)

    return total
    

def part1_original(data):
    total = 0
    
    for line in data:
        left, right = 0,-1

        for i in range(len(line)-1):
            if int(line[i]) > int(line[left]):
                left = i

        for i in range(left+1, len(line)):
            if int(line[i]) > int(line[right]):
                right = i

        num = int(line[left] + line[right])
        total += num

    return total

#--------------------------------------------------------------------


def part2(data):
    total = 0

    for bank in data:
        total += get_joltage(bank, 12)

    return total


