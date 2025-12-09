
def parse(data):
    data = [line.split(',') for line in data]

    return [(int(a), int(b)) for a,b in data]

#====================================================================

def part1(data):
    data = parse(data)

    largest = 0
    for a in range(len(data)-1):
        for b in range(1, len(data)):
            x1,y1 = data[a]
            x2,y2 = data[b]
            area = (abs(x1-x2)+1)* (abs(y1-y2)+1)
            if area > largest:
                largest = area

    return largest

#--------------------------------------------------------------------

def getGridDimensions(reds):
    maxX,maxY = 0, 0
    for x,y in reds:
        if x > maxX:
            maxX = x
        if y > maxY:
            maxY = y
    return maxX+1, maxY+1

def order(a,b):
    return min(a,b), max(a,b)

def getBorders(reds:list) -> set:
    borders = set()

    for a in range(len(data)-1):
        for b in range(1, len(data)):
            x1,y1 = data[a]
            x2,y2 = data[b]

            # veritcal
            if x1 == x2:
                x1,x2 = order(x1,x2)
                for y in range(x1, x2+1):
                    borders.add((x1,y))

            continue
            # horizontal
            elif y1 == y2:
                y1,y2 = order(y1,y2)
                for x in range(y1,y2+1):
                    borders.add((x,y1))
    return borders


def getValid(reds):
    borders = getBorders(reds)
    valids = set() 

    maxX, maxY = getGridDimensions(reds) 

    for y in range(maxY)
        inside = False

        for x in range(maxX):
            if (x,y) in borders:
                inside = not inside

            valids.add((x,y))



            if (x,y) in borders and not inside:
                inside = True
            elif not (x,y) in borders and inside:
                inside = False

            if inside:
                valids.add((x,y))

    return valids


def part2(data):

    # red cells: vertices from puzzle input
    # green cells: borders b/w red cells
    #   also, anything that sees a border in 3 directions
    
    reds = parse(data)

    # borders
    
            


