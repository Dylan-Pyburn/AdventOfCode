
def parse(data):
    return [(line[0], int(line[1:])) for line in data]

#====================================================================

def part1(data):
    count = 0
    instructions = parse(data)

    pos = 50
    for dir, val in instructions:
        pos += val if dir == 'R' else -1*val
        pos = pos % 100

        if pos == 0:
            count += 1

    return count

#--------------------------------------------------------------------

def part2(data):
    count = 0
    instructions = parse(data)

    pos = 50
    for dir, val in instructions:
        for _ in range(val):
            if dir == 'R':
                pos += 1
            else:
                pos -= 1

            if pos == -1 or pos == 100:
                pos %= 100
            
            if pos == 0:
                count += 1
        
      

    return count
        
        



