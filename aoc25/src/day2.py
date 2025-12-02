
def parse(data):
    data = data[0].split(",")
    data = [item.split('-') for item in data]
    return [(int(a), int(b)) for a,b in data]

#====================================================================

def part1(data):
    ranges = parse(data)

    total = 0
    for a,b in ranges: 
        for i in range(a,b+1):
            numstr = str(i)

            if len(numstr) % 2 == 1:
                continue

            half = len(numstr) // 2
            if numstr[half:] == numstr[:half]:
                print(i, half )
                total += i

    return total

#--------------------------------------------------------------------

def has_repeat(num:str) -> bool:
    # use a sliding window appraoch,
    # max window size is half of the length

    for window in range(0, len)


def part2(data):
    ranges = parse(data)

    total = 0
    for a,b in ranges:
        for i in range(a,b+1):
            numstr = str(i)


