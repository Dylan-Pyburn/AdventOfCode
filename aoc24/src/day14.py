import os

def parse(data):
    robots = []
    for line in data:
        p,v = line.split()
        px,py = p[2:].split(',')
        vx,vy = v[2:].split(',')
        robots.append((int(px), int(py), int(vx), int(vy)))
    return robots


#====================================================================

HEIGHT = 103
WIDTH  = 101
NUM_TURNS = 100

def get_state(robots, num_turns):
    final_locations = []

    # calculate final position of each robot
    for px,py,vx,vy in robots:
        dx = (px + vx * num_turns) % WIDTH
        dy = (py + vy * num_turns) % HEIGHT

        final_locations.append((dx,dy))

    return final_locations


def part1(data):
    robots = parse(data)
    
    final_locations = get_state(robots, 100)

    # find robots per sector
    sector_counts = [0,0,0,0]
    LOW_X  = WIDTH // 2
    HIGH_X = (WIDTH+1) // 2
    LOW_Y  = HEIGHT // 2
    HIGH_Y = (HEIGHT+1) // 2
    for x,y in final_locations:
        if x == LOW_X or y == LOW_Y:
            continue

        # Q1 or Q3
        if x <= LOW_X:
            if y <= LOW_Y:
                sector_counts[0] += 1
            else:
                sector_counts[2] += 1
        # Q2 or Q4
        else:
            if y <= LOW_Y:
                sector_counts[1] += 1
            else:
                sector_counts[3] += 1

            
    total = 1
    for count in sector_counts:
        total *= count

    '''

    '''
    return total

        
#--------------------------------------------------------------------

def get_num_clusters(grid):

    clusters = []
    for y in range(HEIGHT):
        for x in range(WIDTH):
            if grid[y][x] == '*':

                found = False
                for i in range(len(clusters)):
                    for cx,cy in clusters[i]:
                        if cx in [x+1, x-1] or cy in [y+1, y-1]:
                            found = True
                            break
                    if found:
                        clusters[i].add((x,y))
                        break

                if not found:
                    clusters.append({(x,y)})

    return len(clusters)


def part2(data):
    robots = parse(data)

    turn_num = 1
    while True:
        state = get_state(robots, turn_num)
        
        grid = [['.' for _ in range(WIDTH)] for _ in range(HEIGHT)]
        for x,y in state:
            grid[y][x] = '*'
    
        num_clusters = get_num_clusters(grid)
        if num_clusters < 250:
            for row in grid:
                print(''.join(row))
            print(f'turn {turn_num}')
            input("press [ENTER] to continue...")


        turn_num += 1
        if turn_num % 1000 == 0:
            print(turn_num)

 
