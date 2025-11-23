def parse_prize(data, p2):
    data = data.split(" ")
    x   = int(data[1][2:-1]) 
    y   = int(data[2][2:]) 
    
    if p2:
        x += 10000000000000
        y += 10000000000000
    return x,y

def parse_button(data):
    data = data.split(" ")
    dx   = int(data[2][2:-1]) 
    dy   = int(data[3][2:]) 
    return dx,dy

def parse(data, p2=False):
    machines = []
    
    i = 0
    while i< len(data):
        a, b, p = data[i], data[i+1], data[i+2]
        button_a = parse_button(a)
        button_b = parse_button(b)
        prize    = parse_prize(p, p2)
        machines.append((button_a, button_b, prize))
        i += 4

    return machines
        
#====================================================================

'''
    LMAOOOOOOO HOW DID I GET THIS RIGHT ON THE FIRST TRY
'''

COST_A = 3
COST_B = 1

def part1(data):
    machines = parse(data, True)

    total_cost = 0
    for machine in machines:
        print(machine)
        a,b,p = machine
        ax,ay = a
        bx,by = b
        px,py = p

        matches = []
        an = 1
        while ax*an <= px:
            # a potential match
            if (px-ax*an) % bx == 0:
                bn = (px-ax*an) // bx

                if ay*an + by*bn == py:
                    matches.append((an,bn))
                    print((an,bn))
            an += 1
        
        # if there are no possible wins then skip
        if len(matches) == 0:
            continue

        min_cost = 99999
        for an,bn in matches:
            cost = COST_A*an + COST_B*bn
            if cost < min_cost:
                min_cost = cost

        total_cost += min_cost
                
    return total_cost


#--------------------------------------------------------------------

def part2(data):
	pass


