
def combine_ranges(data):
    lows,highs = [], []
    for low, high in data:
        lows.append(low)
        highs.append(high)
    lows.sort()
    highs.sort()
    
    together = [(l,r) for l,r in zip(lows,highs)]


    ranges = []
    l,r = 0,0

    while l < len(lows):
        if r+1 < len(lows) and highs[r] >= lows[r+1]:
                r += 1

        else:
            ranges.append((lows[l],highs[r]))
            r += 1
            l = r

    return ranges


def parse(data):
    for i in range(len(data)):
        if data[i] == '': 
            break
    
    ranges = [r.split('-') for r in data[:i]]
    ranges = [(int(l), int(r)) for l,r in ranges]

    ingredients = data[i+1:]
    ingredients = [int(i) for i in ingredients]

    return ranges, ingredients
    

#====================================================================

def count(ranges, values):
    v, total = 0,0
    for l, h in ranges:
        
        # skip everything below the range we're checking
        while values[v] < l:
            v += 1

        # count everything that is in the range
        while v < len(values) and values[v] <= h:
            total += 1
            v += 1
    return total


def part1(data):
    ranges, ingredients = parse(data)
    ranges = combine_ranges(ranges)

    return count(ranges, sorted(ingredients))
    
    checked = set()

    total = 0
    for l,h in ranges:
        for i in ingredients:
            if i in checked:
                continue

            if l <= i and i <= h:
                total += 1
                checked.add(i)

    return total

def part1_slow(data):
    ranges, ingredients = parse(data)

    checked = set()
    total = 0

    for l,h in ranges:
        for i in ingredients:
            if i in checked:
                continue

            if l <= i and i <= h:
                total += 1
                checked.add(i)

    return total

#--------------------------------------------------------------------

def part2(data):
    ranges, _ = parse(data)
    ranges = combine_ranges(ranges)
    
    total = 0
    for low, high in ranges:
        total += high -low + 1

    return total


