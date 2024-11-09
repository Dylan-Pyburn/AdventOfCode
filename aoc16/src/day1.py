
def part1(data):
    
    data = data[0].split(', ')
    data = [(d[0],int(d[1:])) for d in data]

    # starting dir is N
    dir = 0
    x,y = 0,0

    
    for d,n in data:
        if n > 50:
            print("yes")
        if d == 'L':
            dir -= 1
        elif d == 'R':
            dir += 1

        dx,dy = 0,0
        match dir % 4:
            # north
            case 0:
                dy=n
            # east
            case 1:
                dx=n
            # south
            case 2:
                dy=n*-1
            # west
            case 3:
                dx=n*-1
            case _:
                print("default")

        x,y = x+dx, y+dy

    return abs(x) + abs(y) 



def part2(data):

    data = data[0].split(', ')
    data = [(d[0],int(d[1:])) for d in data]

    # starting dir is N
    dir = 0
    x,y = 0,0

    
    visited = []
    for d,n in data:
        if d == 'L':
            dir -= 1
        elif d == 'R':
            dir += 1
        

        for _ in range(n):
            dx,dy = 0,0
            match dir % 4:
                # north
                case 0:
                    dy=1
                # east
                case 1:
                    dx=1
                # south
                case 2:
                    dy=-1
                # west
                case 3:
                    dx=-1
                case _:
                    print("default")

            x,y = x+dx, y+dy

            if (x,y) in visited:
                return abs(x) + abs(y)
            else:
                visited.append((x,y))
            
    return abs(x) + abs(y)
