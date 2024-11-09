with open('input11.txt') as file:
    data = file.readlines()
    data = [ list(line.strip()) for line in data ]
    original = data.copy()

def get_num_occupied():

    # get the number of occupied seats
    occupied = 0
    for row in data:
        for seat in row:
            if seat == '#':
                occupied += 1

    return occupied

def get_adjacent_count(row, col):
    adjacentCount = 0
    currentRow = data[row]

    # check to the right
    if col < len(currentRow)-1:
        if currentRow[col+1] == '#':
            adjacentCount += 1

    # check to the left
    if col > 0:
        if currentRow[col-1] == '#':
            adjacentCount += 1

    # check above
    if row > 0:
        if data[row-1][col] == '#':
            adjacentCount += 1
            
        if col > 0:
            if data[row-1][col-1]== '#': 
                adjacentCount += 1
        
        if col < len(currentRow) -1:
            if data[row-1][col+1] == '#':
                adjacentCount += 1

    # check below
    if row < len(data)-1:
        if data[row+1][col] == '#':
            adjacentCount += 1
            
        if col > 0:
            if data[row+1][col-1] == '#':
                adjacentCount += 1
        
        if col < len(currentRow) -1:
            if data[row+1][col+1] == '#': adjacentCount += 1

    return adjacentCount

def run_rules():
    newArrangement = []

    for row in range(len(data)):
        currentRow = data[row]
        newRow = []

        for col in range(len(currentRow)):
            if currentRow[col] == '.':
                newRow.append('.')
                continue

            adjacentCount = get_adjacent_count(row,col)

            if currentRow[col] == 'L' and adjacentCount == 0:
                newRow.append('#')

            elif currentRow[col] == '#' and adjacentCount >= 4:
                newRow.append('L')

            else:
                newRow.append(currentRow[col])

        newArrangement.append(newRow)

    for i in range(len(data)):
        data[i] = newArrangement[i]

def get_final_count():

    prev = data.copy()
    run_rules()

    while data != prev:
        prev = data.copy()
        run_rules()

    return get_num_occupied()

print(get_final_count())

#part 2
data = original.copy()
#data = [list(line) for line in data]

def get_adjacent_count(row, col):
    adjacentCount = 0

    iU, iD, jL, jR = row-1, row+1, col-1, col+1
    N,S,E,W,NE,SE,NW,SW = False, False, False, False, False,False,False,False

    while not (N and S and E and W and SE and SW and NE and NW):
        if not N and iU >= 0:
            if data[iU][col] == '#':
                adjacentCount += 1
                N=True
            
            elif data[iU][col] == 'L':
                N = True
        else:
            N=True

        if not S and iD <= len(data)-1:
            if data[iD][col] == '#':
                adjacentCount += 1
                S=True
            
            elif data[iD][col] == 'L':
                S = True
        else:
            S=True

        if not E and jR <= len(data[row])-1:
            if data[row][jR] == '#':
                adjacentCount += 1
                E=True
            
            elif data[row][jR] == 'L':
                E = True
        else:
            E=True
    
        if not W and jL >= 0:
            if data[row][jL] == '#':
                adjacentCount += 1
                W=True
            
            elif data[row][jL] == 'L':
                W = True
        else:
            W=True

        if not NE and iU >= 0 and jR <= len(data[row])-1:
            if data[iU][jR] == '#':
                adjacentCount += 1
                NE = True
            elif data[iU][jR] == 'L':
                NE = True
        else:
            NE=True

        if not SE and iD <= len(data)-1 and jR <= len(data[row])-1:
            if data[iD][jR] == '#':
                adjacentCount += 1
                SE = True
            elif data[iD][jR] == 'L':
                SE = True
        else:
            SE=True

        if not NW and iU >= 0 and jL >=0:
            if data[iU][jL] == '#':
                adjacentCount += 1
                NW = True
            elif data[iU][jL] == 'L':
                NW = True
        else:
            NW=True

        if not SW and iD <= len(data)-1 and jL >= 0:
            if data[iD][jL] == '#':
                adjacentCount += 1
                SW = True
            elif data[iD][jL] == 'L':
                SW = True
        else:
            SW=True

        iU -= 1
        iD +=1
        jL -= 1
        jR +=1

    return adjacentCount

def run_rules():
    newArrangement = []

    for row in range(len(data)):
        currentRow = data[row]
        newRow = []

        for col in range(len(data[row])):
            if currentRow[col] == '.':
                newRow.append('.')
                continue

            adjacentCount = get_adjacent_count(row,col)

            if currentRow[col] == 'L' and adjacentCount == 0:
                newRow.append('#')

            elif currentRow[col] == '#' and adjacentCount >= 5:
                newRow.append('L')

            else:
                newRow.append(currentRow[col])
        newArrangement.append(newRow)

    for i in range(len(data)):
        data[i] = newArrangement[i]

def get_final_count():
    prev = data.copy()
    run_rules()

    while data != prev:
        prev = data.copy()
        run_rules()

    return get_num_occupied()

print(get_final_count())
