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

def get_num_clusters(state):
    total = 0
    seen = set()

    def explore(x,y):
        dirs = [(x+1,y),(x-1,y),(x,y+1),(x,y-1)]

        seen.add((x,y))
        
        for dx,dy in dirs:
            if (dx,dy) in state and not (dx,dy) in seen:
                explore(dx,dy)

    for x,y in state:
        if not (x,y) in seen:
            total += 1
        explore(x,y)

    return total 


def part2(data):
    robots = parse(data)

    turn_num = 0
    searching = True
    while searching:
        state = get_state(robots, turn_num)
        #state = set(s for s in state)
    
        num_clusters = get_num_clusters(state)
        if num_clusters < 200:
            grid = [['.' for _ in range(WIDTH)] for _ in range(HEIGHT)]
            for x,y in state:
                grid[y][x] = '*'
            for row in grid:
                print(''.join(row))
            print(turn_num)
            
            cmd = input("[q] to quit, [ENTER] to continue > ")
            if cmd == "q":
                searching = False
        
        
        if searching:
            turn_num += 1
            if turn_num % 1000 == 0:
                print(turn_num)

    return turn_num
