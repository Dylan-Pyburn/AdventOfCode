with open('input24.txt') as file:
    data = file.readlines()
    data = [ line.strip() for line in data ]

def parse(line):
    dirs = []

    while len(line) > 0:
        first = line[0]

        if first in ['e', 'w']:
            dirs.append(first)
            line = line[1:]

        else:
            second = line[1]
            dirs.append(first+second)
            line = line[2:]
    
    return dirs

data = [ parse(line) for line in data ]
black = set()

for line in data:
    x, y, z = 0, 0 ,0

    for dir in line:
        # y, z
        if dir == 'nw':
            y += 1
            z -= 1
        elif dir == 'se':
            y -= 1
            z += 1
        
        # x, y
        elif dir == 'w':
            x -= 1
            y += 1
        elif dir == 'e':
            x += 1
            y -= 1
        
        # x, z
        elif dir == 'ne':
            x += 1
            z -= 1
        elif dir == 'sw':
            x -= 1
            z += 1

    point = (x,y,z)
    if point not in black:
        black.add(point)
    else:
        black.remove(point)

print(len(black))

def get_adjacent_count(point):
    x,y,z = point
    count = 0
    for (i,j,k) in [ (0,1,-1), (0,-1,1), (-1,1,0), (1,-1,0), (1,0,-1), (-1,0,1) ]:
        if (x+i, y+j, z+k) in black:
            count += 1
    return count

for _ in range(100):
    newBlack = set()
    adjacentPoints = set()

    for (x,y,z) in black:
        for (i,j,k) in [ (0,1,-1), (0,-1,1), (-1,1,0), (1,-1,0), (1,0,-1), (-1,0,1) ]:
            adjacentPoints.add((x+i, y+j, z+k))

    for (x,y,z) in black:
        count = get_adjacent_count((x,y,z))
        if count == 1 or count == 1:
            newBlack.add((x,y,z))

    for (x,y,z) in adjacentPoints:
        count = get_adjacent_count((x,y,z))
        if (x,y,z) in black and (count==1 or count==2):
            newBlack.add((x,y,z))
        if (x,y,z) not in black and count==2:
            newBlack.add((x,y,z))
    
    black = newBlack
    
print(len(black))