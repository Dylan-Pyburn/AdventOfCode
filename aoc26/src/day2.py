

from typing import DefaultDict


def parse(data):
    return data[0]

#====================================================================

# map puzzle input chars to indexes in the repeating sequence
COLORS = {'r':0, 'o':1, 'y':2, 'g':3, 'b':4, 'v':5}

def get_distance(curr:int, next:int) -> int:
    '''Return the distance from one color to the next'''
    if next > curr:
        return  next - curr
    elif next < curr:
        return 6 - curr + next
    else:
        return 6

def part1(data):
    data = parse(data)
    
    dist = 0
    curr = COLORS['r']
    for color in data:
        next =  COLORS[color]
        dist += get_distance(curr, next)
        curr = next

    return dist


#====================================================================

def part2(data):
    data = parse(data)

    # Store how many times each color appears {color's index : number of occurences}
    counts = DefaultDict(int)
    for c in data:
        counts[ COLORS[c] ] += 1

    dist = 0
    curr = COLORS['r']
    while any(v > 0 for v in counts.values()):
        # check 6 away, then 5, then 4... and so on
        # while there is atleast one color left it's guaranteed to find something
        for dx in range(6):
            next = (curr - dx) % 6
            if counts[next] > 0:
                dist += get_distance(curr, next)
                counts[next] -= 1
                curr = next
                break

    return dist

