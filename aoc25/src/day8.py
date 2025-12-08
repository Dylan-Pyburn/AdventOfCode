
# put each point in its own circuit (set)
def parse(data):
    data = [line.split(',') for line in data]
    data = [{(int(x), int(y), int(z))} for x,y,z in data]
    return data

#====================================================================

def distance(a, b) -> int:
    xa, ya, za = a
    xb, yb, zb = b
    return abs(xa-xb) + abs(ya-yb) + abs(za-zb)


def find(closest, )


def part1(data):
    circuits = parse(data)

    print(a+b)

#--------------------------------------------------------------------

def part2(data):
    pass


