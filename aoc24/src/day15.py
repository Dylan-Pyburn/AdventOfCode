
def parse(data):
    layout = []
    moves = []

    for line in data:
        if line == '':
            continue
        elif line[0] == '#':
            layout.append([c for c in line])
        else:
            moves.append(line)
    return layout, moves

#====================================================================

dirs = {'^':(0,-1), 'v':(0,1), '<':(-1,0), '>':(1,0)}

def find_robot(grid):
    rx,ry = 0,0
    for r in range(len(grid)):
        for c in range(len(grid[r])):
            if grid[r][c] == '@':
                rx,ry = c,r
    return rx,ry

def sum_coords(layout, char='O'):
    total = 0
    
    for row in range(len(layout)):
        for col in range(len(layout[row])):
            if layout[row][col] == char:
                total += 100*row + col

    return total


def part1(data):
    grid, moves = parse(data)
    rx,ry = find_robot(grid)

    for line in moves:
        for move in line:
            layout = [''.join(line) for line in grid]
            
            dx,dy = dirs[move]
            nx = rx + dx
            ny = ry + dy

            # trying to move into wall
            # do nothing
            if grid[ny][nx] == '#':
                continue

            # move to free space
            elif grid[ny][nx] == '.':
                grid[ny][nx] = '@'
                grid[ry][rx] = '.'
                rx,ry = nx,ny

            # push barrel
            else:
                # find end of a line of barrels:
                bx,by = nx,ny
                while grid[by][bx] == 'O':
                    bx += dx
                    by += dy

                # if the end of the line is a wall do nothing
                if grid[by][bx] == '#':
                    continue
                
                # empty space
                elif grid[by][bx] == '.':
                    grid[by][bx] = 'O'
                    grid[ny][nx] = '@'
                    grid[ry][rx] = '.'
                    rx,ry = nx,ny


    return sum_coords(grid)                

#--------------------------------------------------------------------

def convert_layout(original):
    new_layout = []
    for line in original:
        new_line = ''
        for c in line:
            if c == '#':
                new_line += '##'
            elif c == 'O':
                new_line += '[]'
            elif c == '.':
                new_line += '..'
            else:
                new_line += '@.'
        new_layout.append([c for c in new_line])
    return new_layout

def part2(data):
    original, moves = parse(data)
    grid = convert_layout(original)
    rx,ry = find_robot(grid)

    for line in moves:
        for move in line:
            layout = [''.join(line) for line in grid]
            
            dx,dy = dirs[move]
            nx = rx + dx
            ny = ry + dy

            # trying to move into wall
            # do nothing
            if grid[ny][nx] == '#':
                continue

            # move to free space
            elif grid[ny][nx] == '.':
                grid[ny][nx] = '@'
                grid[ry][rx] = '.'
                rx,ry = nx,ny

            # push barrel
            elif move in ['<', '>']:
                # find the end of the line of barrels horizontally
                bx,by = nx,ny
                while grid[by][bx] in ['[',']']:
                    bx += dx
                    by += dy
                
                # can't push into a wall
                if grid[by][bx] == '#':
                    continue

                # push the barrels
                while bx != nx:
                    grid[by][bx] = grid[by][bx-dx]
                    bx -= dx
                grid[ny][nx] = '@'
                grid[ry][rx] = '.'
                ry,rx = ny,nx

            # push barrels vertically
            elif move in ['^', 'v']:
                # find the other side of the barrel
                nnx = nx+1 if grid[ny][nx] == '[' else nx-1

                # find end of a line of barrels
                bx,by = nx,ny
                while grid[by][bx] == grid[ny][nx]:
                    bx += dx
                    by += dy
                

                # if the end of the line is a wall or an unaligned barrel
                # do nothing
                if grid[by][bx] != '.' or grid[by][nnx] != '.':
                    continue
                
                # move the barrels
                grid[by][bx] = grid[ny][nx]
                grid[by][nnx] = grid[ny][nnx]
                grid[ny][nx] = '@'
                grid[ry][rx] = '.'
                grid[ny][nnx] = '.'
                rx,ry = nx,ny

    for line in [''.join(line) for line in grid]:
        print(line)
    return sum_coords(grid, '[')
        


