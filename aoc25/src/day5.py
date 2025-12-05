def build_ranges(data):
    data    = [line.split('-') for line in data]
    data    = [(low,high) for low,high in data]
    lows    = sorted([int(low) for low,_ in data])
    highs   = sorted([int(high) for _,high in data])

    ranges = []
    l,h = 0,0

    while l < len(lows) - 1:
        while h < len(highs) - 1:
            
            # find the best high
            while h < len(highs) - 1 and highs[h] > lows[h+1]:
                h += 1

            # add the point
            ranges.append((lows[l], highs[h]))

            # after range has been found, find new low
            while l < len(lows) -1 and lows[l] < highs[h]:
                l += 1

    return ranges


def parse(data):
    for i in range(len(data)):
        if data[i] == '': 
            break

    ranges,ids = data[:i], data[i+1:]

    return build_ranges(ranges), [int(id) for id in ids]
    

#====================================================================

def part1(data):
    ranges, ids = parse(data)
    
    for l,h in ranges:
        print(l,h)

#--------------------------------------------------------------------

def part2(data):
	pass


