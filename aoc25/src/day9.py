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


def getGridDimensions(points):
    maxX,maxY = 0, 0
    for x,y in points:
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

def genBorder(corners:list) -> set:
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

# coord compression
points = []
cpoints = []
LX,LY = {},{}   # compressed coords
RX,RY = {},{}   # origial coords

def compress(points):
    X,Y = set(x for x,_ in points), set(y for _,y in points)

    for i,x in enumerate(sorted(X)):
        LX[x] = i*2
        RX[i*2] = x
    for i,y in enumerate(sorted(Y)):
        LY[y] = i*2
        RY[i*2] = y

def lookup(i):
    return LX[points[i][0]],LY[points[i][1]]

def fill(border:set):
    shape = border.copy()

    # find a point inside
    mx, my = 10000, 10000
    for x,_ in border:
        mx = x if x < mx else mx
    for y in [y for x,y in border if x == mx]:
        my = y if y < my else my

    x,y = mx+1, my+1
    dir = [(-1,0),(1,0),(0,-1),(0,1)]
    
    check = [(x+dx,y+dy) for dx,dy in dir]

    while len(check) > 0:
        x,y = check.pop()

        if (x,y) in shape:
            continue
        shape.add((x,y))

        for dx,dy in dir:
            check.append((x+dx,y+dy))    

    return shape


def check(shape, x1,y1,x2,y2):
    x1,x2 = order(x1,x2)
    y1,y2 = order(y1,y2)
    x3,y3 = x1,y2
    x4,y4 = x2,y1

    perimeter = genBorder([(x1,y1), (x2,y2), (x3,y3),(x4,y4)])
    

    '''
    for zx in range(x1,x2+1):
        for zy in range(y1,y2+1):
            if not (zx,zy) in shape:
                return False
    '''

    return True


def part2(data):
    global points, cpoints
    points = parse(data)
    #grid   = genGrid(genBorder(points))
    compress(points)
    
    cpoints = [lookup(i) for i in range(len(points))]
    cborder = genBorder(cpoints)

    cshape = fill(cborder)
    #cgrid   = genGrid(cshape)

    largest = 0
    for a in range(len(cpoints)-1):
        for b in range(1, len(cpoints)):
            x1,y1 = cpoints[a]
            x2,y2 = cpoints[b]

            # much faster than checking the square first
            xa,ya = RX[x1], RY[y1]
            xb,yb = RX[x2], RY[y2]
            area = (abs(xa-xb)+1) * (abs(ya-yb)+1)
            if area > largest:
                if check(cshape,x1,y1,x2,y2):
            
                    #print(area)
                    largest = area
            
    return largest

    return None




def order(a,b):
    return min(a,b), max(a,b)
'''
MEM = {}
def check_old(borders:set,maxX,maxY,x1,x2,y1,y2) -> bool:
    x3,y3 = x1,y2
    x4,y4 = x2,y1

    perimeter = genBorder([(x1,y1), (x2,y2), (x3,y3),(x4,y4)])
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

def part2_old(data):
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

                print("check")

                if check_old(borders,maxX,maxY,x1,x2,y1,y2):
                    print(area)
                    largest = area
            
    return largest
'''

