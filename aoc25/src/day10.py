
def parse(data):
    machines = []
    for line in data:
        line = line.split()
        goal = [0 if c == '.' else 1 for c in line[0][1:-1]]
        buttons = [[int(b) for b in button[1:-1].split(",")] for button in line[1:-1]]
        joltages = [int(v) for v in line[-1][1:-1].split(',')]
        machines.append((goal, buttons, joltages))
    return machines

#====================================================================

def getTarget(goal):
    goal = [b for b in reversed(goal)]
    target = 0
    for bit in goal:
        target *= 2
        target += bit
    return target

def getButtons(buttons):
    masks = []
    for button in buttons:
        button = reversed(button)
        mask = 0
        for num in button:
            mask += 2**num
        masks.append(mask)
    return masks


def part1(data):
    data = parse(data)
    total = 0
    for goal, buttons, _ in data:
        target = getTarget(goal)
        masks  = getMasks(buttons)        

        #---- BFS to find -----------------------

        states      = {}  # seen machine states - keys: int whose bits rep a state, val: num of presses to get there
        check       = [0] # states to check after a press. 0 is the starting state
        states[0]   = 0   # initially (after 0 presses) everything is off

        while len(check) > 0:
            currState = check.pop(0)

            # found the right state
            if currState == target:
                total += states[currState]
                break

            # find all states one press away from curr state
            for mask in masks:
                nextState = currState ^ mask
                if not nextState in states:
                    states[nextState] = states[currState] + 1
                    check.append(nextState)

    return total
    

#--------------------------------------------------------------------

def part2(data):
	pass


