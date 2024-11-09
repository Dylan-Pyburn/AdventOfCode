
with open('input7.txt') as file:
    data = file.readlines()
    data = [ line.strip() for line in data ]
    #data = [ line for line in data if 'shiny gold' in line ]


def get_num_bags(color):
    lines = [ line for line in data if color in line and line.index(color) != 0 ]
    allColors = []

    if len(lines) == 0:
        return []

    else:
        colors = [ line[:line.index('bags')-1] for line in lines ]
        colors = [ color for color in colors if color not in allColors ]
        
        unique_bags = []
        for color in colors:
            allColors.append(color)
            bags = get_num_bags(color)

            allColors += bags

        for color in allColors:
            if color not in unique_bags:
                unique_bags.append(color)

        return unique_bags

bags = get_num_bags('shiny gold')
print(len(bags))

# part 2

def get_contents(color):
    rule = ''
    for line in data:
        if rule != '': break
        if line[:line.index(' bags')] == color:
            rule = line

    if 'no' in rule:
        return 1

    rule = rule[rule.index('contain')+8:].split()

    total = 0
    i = 0
    while i < len(rule):
        num = int(rule[i])
        color = rule[i+1] + ' ' + rule[i+2]

        total += num * get_contents(color)

        i += 4

    return total + 1

bagCount = get_contents('shiny gold')
print(bagCount-1)


