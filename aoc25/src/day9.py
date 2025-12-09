from collections import defaultdict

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

def genGrid(points):
    maxX,maxY = getGridDimensions(points)
    
    grid = []
    for row in range(maxY,-1,-1):
        line = []
        for col in range(maxX+1):
            line.append( '0' if (col, row) in points else '.')        
        grid.append(line)
    grid.append([str(i) for i in range(maxX+1)])
    return grid

def order(a,b):
    return min(a,b), max(a,b)

def getBorders(corners:list) -> set:
    corners.append(corners[0])
    borders = set()

    for i in range(len(corners)-1):
        x1,y1 = corners[i]
        x2,y2 = corners[i+1]

        # veritcal
        if x1 == x2:
            y1,y2 = order(y1,y2)
            for y in range(y1, y2+1):
                borders.add((x1,y))

        # horizontal
        elif y1 == y2:
            x1,x2 = order(x1,x2)
            for x in range(x1,x2+1):
                borders.add((x,y1))



    return borders

MEM = {}
def check(borders:set,maxX,maxY,x1,x2,y1,y2) -> bool:
    x3,y3 = x1,y2
    x4,y4 = x2,y1

    perimeter = getBorders([(x1,y1), (x2,y2), (x3,y3),(x4,y4)])
    pcheck = set(b for b in borders if not b in MEM)

    for x,y in perimeter:
        if (x,y) in MEM:
            continue

        numBorders = 0
        for dx in range(x,-1,-1):
            if (dx,y) in borders:
                numBorders += 1
                break
        
        for dx in range(x,maxX+1):
            if (dx,y) in borders:
                numBorders += 1
                break

        for dy in range(y,-1,-1):
            if (x,dy) in borders:
                numBorders += 1
                break

        for dy in range(y,maxY+1):
            if (x,dy) in borders:
                numBorders += 1
                break
    
        MEM[(x,y)] = numBorders == 4

    return all(MEM[(x,y)] for x,y in perimeter)



def part2(data):
    corners = parse(data)
    borders = getBorders(corners)

    #grid = genGrid(borders)
    
    xb = defaultdict(set)
    yb = defaultdict(set)
    for x,y in borders:
        xb[x].add(y)
        yb[y].add(x)

    # all four corners are in then its valid
    maxX,maxY = getGridDimensions(corners)
    largest = 0
    for a in range(len(corners)-1):
        for b in range(1, len(corners)):
            x1,y1 = corners[a]
            x2,y2 = corners[b]

            # much faster than checking the square first
            area = (abs(x1-x2)+1) * (abs(y1-y2)+1)
            if area > largest:
                if check(borders,maxX,maxY,x1,x2,y1,y2):
                    largest = area
            
    return largest


