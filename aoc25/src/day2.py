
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
                total += i

    return total

#--------------------------------------------------------------------

def is_invalid(num:str) -> bool:
    numstr = str(num)

    # try different window sizes
    for w in range(1, len(numstr)//2+1):
        if not len(numstr) % w == 0:
            continue

        # split the number into equal size chunks
        # max window size is half of the length
        chunks = [numstr[i:i+w] for i in range(0, len(numstr), w)]
    
        if all(chunks[0] == chunks[i] for i in range(1,len(chunks))):
            return True
        
    return False

            
def part2(data):
    ranges = parse(data)

    total = 0
    for a,b in ranges:
        for i in range(a,b+1):

            if is_invalid(i):
                total += i

    return total


