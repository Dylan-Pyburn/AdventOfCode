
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

def getBorders(reds:list) -> set:
    borders = set()

    for a in range(len(reds)-1):
        for b in range(1, len(reds)):
            x1,y1 = reds[a]
            x2,y2 = reds[b]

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


def getValids(reds):
    borders = getBorders(reds)
    #grid = genGrid(borders)

    valids = {p for p in borders} 

    maxX, maxY = getGridDimensions(reds) 

    seen
    for y in range(maxY):
        for x in range(maxX):
            if (x,y) in borders:
                continue

            numBorders = 0

            # up
            for dy in range(y,maxY):
                if (x,dy) in borders:
                    numBorders += 1
                    break
            # down
            for dy in range(y):
                if (x,dy) in borders:
                    numBorders += 1
                    break
            # right
            for dx in range(x,maxX):
                if (dx,y) in borders:
                    numBorders += 1
                    break
            # left
            for dx in range(x):
                if (dx,y) in borders:
                    numBorders += 1
                    break

            if numBorders == 4:
                valids.add((x,y))

            #grid = genGrid(valids)
            pass

    return valids

def check(valids, x1,x2,y1,y2):
    #grid = genGrid(valids)
    x1,x2 = order(x1,x2)
    y1,y2 = order(y1,y2)

    for a in range(y1,y2+1):
        for b in range(x1,x2+1):
        
            if not (b,a) in valids:
                return False

    return True

    

def part2(data):

    # red cells: vertices from puzzle input
    # green cells: borders b/w red cells
    #   also, anything that sees a border in 3 directions
    
    reds = parse(data)
    valids = getValids(reds)

    #grid = genGrid(valids)

    largest = 0 
    for a in range(len(reds)-1):
        for b in range(1, len(reds)):
            x1,y1 = reds[a]
            x2,y2 = reds[b]

            isValid = check(valids, x1,x2,y1,y2)
            if isValid:
                area = (abs(x1-x2)+1)* (abs(y1-y2)+1)
                if area > largest:
                    largest = area
            
    return largest


