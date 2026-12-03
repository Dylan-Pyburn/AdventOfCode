
def parse(data):
    pass

#====================================================================

def part1(data):
    # for each top left corner
    #    for each top right corner
    #       for each bottom left corner]
    #           is there a bottom right corner?

    height = len(data)
    width  = len(data[0])
    count = 0

    # there can't be a top-left in the last row or col
    for upperRow in range(height - 1):
        for leftCol in range(width - 1):
            if not data[upperRow][leftCol] == '#':
                continue

            # search for top-right corners
            for rightCol in range(leftCol+1, width):
                if not data[upperRow][rightCol] == '#':
                    continue

                # top-right found. based off the length of this side,
                # check the bottom left and right
                dx = rightCol - leftCol
                lowerRow = upperRow + dx

                if lowerRow >= height:
                    continue

                if data[lowerRow][leftCol] == '#' and data[lowerRow][rightCol] == '#':
                    count += 1
                
    return count

                

#====================================================================

def part2(data):
    #  ....#..  corner1 
    #  .......         
    #  #......  corner4
    #  .......         
    #  ......#  corner2
    #  .......         
    #  ..#....  corner3

    # for non-rotated, let corners 1,2,3 and 4 be
    # upper left, upper right, lower left, lower right

    # imagine that rotated clockwise, such that
    # corner1 is the upper-most corner
    # corner2 is the right-most corner
    # corner3 is the bottom-most corner
    # corner4 is the left-most corner

    height = len(data)
    width  = len(data[0])
    count = 0

    # search for corner1
    for r1 in range(height - 1):
        for c1 in range(width - 1):
            if not data[r1][c1] == '#':
                continue

            # search for corner 2
            # to the right of and same or lower row as corner 1
            for r2 in range(r1, height-1):
                for c2 in range(c1+1, width):
                    if not data[r2][c2] == '#':
                        continue

                    # calculate the distance
                    dx = c2 - c1
                    dy = r2 - r1

                    # find the other two corners
                    r3 = r2 + dx
                    c3 = c2 - dy
                    r4 = r1 + dx
                    c4 = c1 - dy

                    # check that those corners are in bounds
                    if r3 >= height or c3 < 0 or c4 < 0:
                        continue

                    # check if they are indeed corner spots
                    if data[r3][c3] == '#' and data[r4][c4] == '#':
                        count += 1

    return count


