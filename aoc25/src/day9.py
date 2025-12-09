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

def check(borders:set, xb:dict, yb:dict, x, y) -> bool:
    if (x,y) in borders:
        return True

    if not any(b > y for b in xb[x]):
        return False
    if not any(b < y for b in xb[x]):
        return False
    if not any(b > x for b in yb[y]):
        return False
    if not any(b < x for b in yb[y]):
        return False
    
    return True



def part2(data):

    # red cells: vertices from puzzle input
    # green cells: borders b/w red cells
    #   also, anything that sees a border in 3 directions
    
    corners = parse(data)
    borders = getBorders(corners)

    #grid = genGrid(borders)
    
    xb = defaultdict(set)
    yb = defaultdict(set)
    for x,y in borders:
        xb[x].add(y)
        yb[y].add(x)

    # all four corners are in then its valid
    largest = 0
    for a in range(len(corners)-1):
        for b in range(1, len(corners)):
            x1,y1 = corners[a]
            x2,y2 = corners[b]


            x3,y3 = x1,y2
            x4,y4 = x2,y1
            
            

            if check(borders,xb,yb,x3,y3) and check(borders,xb,yb,x4,y4):
                area = (abs(x1-x2)+1) * (abs(y1-y2)+1)
                if area > largest:
                    largest = area
            
    return largest


