with open('input17.txt') as file:
    data = file.readlines()
    data = [line.strip() for line in data]

def getActivePoints(fourDimensions=False):
    activePoints = set()
    for i in range(len(data)):
        for j in range(len(data[i])):
            if data[i][j] == '#':
                if not fourDimensions:
                    activePoints.add((i,j,0))
                else:
                    activePoints.add((i,j,0,0))
    return activePoints

activePoints = getActivePoints()
for r in range(6):
    newActivePoints = set()
    for x in range(-9-r,r+9):
        for y in range(-9-r, r+9):
            for z in range(-2-r, r+2):

                activeCount = 0
                for i in [-1,0,1]:
                    for j in [-1,0,1]:
                        for k in [-1,0,1]:
                            if i!=0 or j!=0 or k!=0:
                                if (x+i, y+j, z+k) in activePoints:
                                    activeCount += 1

                if (x,y,z) in activePoints and activeCount in [2,3]:
                    newActivePoints.add((x,y,z))
                if (x,y,z) not in activePoints and activeCount == 3:
                    newActivePoints.add((x,y,z))
    activePoints = newActivePoints

print(len(activePoints))

# part 2
activePoints = getActivePoints(True)
for r in range(6):
    newActivePoints = set()
    for x in range(-9-r,r+9):
        for y in range(-9-r, r+9):
            for z in range(-2-r, r+2):
                for w in range(-2-r,r+2):
                    
                    activeCount = 0
                    for i in range(-1,2):
                        for j in range(-1,2):
                            for k in range(-1,2):
                                for p in range(-1,2):
                                    if not (i==0 and j==0 and k==0 and p==0):
                                        if (x+i, y+j, z+k, w+p) in activePoints:
                                            activeCount += 1

                    if (x,y,z,w) in activePoints and activeCount in [2,3]:
                        newActivePoints.add((x,y,z,w))
                    if (x,y,z,w) not in activePoints and activeCount == 3:
                        newActivePoints.add((x,y,z,w))
    activePoints = newActivePoints

print(len(activePoints))

