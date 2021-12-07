from math import sqrt

with open('input20.txt') as file:
    data = file.readlines()
    data = [line.strip() for line in data]

    tiles = {}
    tileNum, tile = 0, []
    for line in data:
        
        if line == '':
            tiles[tileNum] = tile
            tileNum = 0
            tile = []
        
        elif 'Tile' in line:
            tileNum = int(line[5:-1])

        else:
            tile.append(line)
    tiles[tileNum] = tile

def flip_LR(tile):
    newTile = [ l[::-1] for l in tile ]
    return newTile

def rotate_R(tile):
    newTile = ['' for _ in range(len(tile))]
    for i in range(len(tile)):
        for j in range(len(tile[i])):
            newTile[i] += tile[len(tile)-1-j][i]

    return newTile

def get_orientations():
    orientations = {}
    for num, tile in tiles.items():
        tileOrientations = [tile]
        tileOrientations.append(flip_LR(tile))

        for _ in range(3):
            tile = rotate_R(tile)
            tileOrientations.append(tile)
            tileOrientations.append(flip_LR(tile))
    
        orientations[num] = tileOrientations
    
    return orientations

orientations = get_orientations()

def isMatch(t1, t2):
    if t1[0] == t2[-1]:
        return True

    if t1[-1] == t2[0]:
        return True
    
    isMatch = True
    for i in range(len(t1)):
        if t1[i][0] != t2[i][-1]:
            isMatch = False
            break
    if isMatch: 
        return True

    isMatch = True
    for i in range(len(t1)):
        if t1[i][-1] != t2[i][0]:
            isMatch = False
            break
    if isMatch:
        return True

    return False

def get_num_matches(id):
    keyTile = tiles[id]

    idMatches = []
    for num, positions in orientations.items():
        if id != num:
            for o in positions:
                if isMatch(keyTile, o):
                    idMatches.append(num)
                    
                    break

    return idMatches

cornerIDs = []
idMatches= {}
for id, tile in tiles.items():
    matches = get_num_matches(id)
    if len(matches) == 2:
        cornerIDs.append(id)
    
    idMatches[id] = matches

print(cornerIDs)

assert len(cornerIDs) == 4
total = 1
for id in cornerIDs:
    total *= id
print(total)


# part 2
# start by known the top left corner
# 
# repeat:
# find each piece going across the row
# The find the first piece on the next line
# 

def matchRight(t1,t2):
    for i in range(len(t1)):
        if t1[i][-1] != t2[i][0]:
            return False
    return True

def match_below(t1,t2):
    if t1[-1] == t2[0]:
        return True
    else:
        return False

# set up the image grid
dim = int(sqrt(len(tiles)))
idGrid = [ [0 for _ in range(dim)] for _ in range(dim) ]
tileGrid = [ [ [] for _ in range(dim)] for _ in range(dim) ]
used = set()

# place any corner in the topleft
topL =  cornerIDs[0]
idGrid[0][0] = topL
tileGrid[0][0] = tiles[topL]
used.add(topL)

# place the two pieces adjacent to the topL corner
adjacentIds = idMatches[topL]
assert len(adjacentIds) == 2

# place a tile below topL
nextId = adjacentIds[0]
for tile in orientations[nextId]:
    if match_below(tileGrid[0][0], tile):
        idGrid[1][0] = nextId
        tileGrid[1][0] = tile
        break

# placea  tile to the right of topL
nextId = adjacentIds[1]
for tile in orientations[nextId]:
    if matchRight(tileGrid[0][0], tile):
        idGrid[0][1] = nextId
        tileGrid[0][1] = tile
        break

for l in idGrid:
    print(l)


  
       






