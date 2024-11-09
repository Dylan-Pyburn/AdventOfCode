with open('input19.txt') as file:
    data = file.readlines()
    data = [ line.strip() for line in data ]

    rulesData = data[:data.index('')]
    msgs = data[data.index('')+1:]

# parse out the rules
rules = {}
for line in rulesData:
    line = line.split(': ')
    options =  []

    optionsStr = line[1].split(' | ')
    for option in optionsStr:
        options.append(option.split())

    rules[int(line[0])] = options


ruleStrs = {}
def get_possible(ruleNum):
    ruleOptions = rules[ruleNum]

    if ['"a"'] in ruleOptions: return ['a']
    if ['"b"'] in ruleOptions: return ['b']

    if ruleNum in ruleStrs:
        return ruleStrs[ruleNum]

    final = []
    for option in ruleOptions:
        strOps = []
        for rule in option:
            subOps = get_possible(int(rule))
            if len(strOps) == 0:
                strOps = subOps.copy()
    
            else:
                combined = []
                for s in subOps:
                    for op in strOps:
                        combined.append(op+s)
                strOps = combined.copy()
            subOps = []
        for s in strOps:
            final.append(s)

    ruleStrs[ruleNum] = final
    return final

all = get_possible(0)
allSet = set()
for a in all:
    allSet.add(a)

total = 0
for msg in msgs:
    if msg in allSet:
        total += 1

print(total)

# part 2

def solve2():
    total = 0

    r42 = ruleStrs[42]
    r31 = ruleStrs[31]

    size = len(r42[0])

    for msg in msgs:

        # break the string into equal chunks
        in42 = [False for i in range(len(msg) // size)]
        in31 = [False for i in range(len(msg) // size)]

        ch = 0
        for i in range(0, len(msg), size):
            if msg[i:i+size] in r42:
                in42[ch] = True
            if msg[i:i+size] in r31:
                in31[ch] = True
            ch += 1

        count42 = 0
        count31 = 0

        i = 0
        if in42[i]:
            count42 += 1
            i += 1
            while i < len(in42) and in42[i]:
                count42 += 1
                i +=1
            while i < len(in31) and in31[i]:
                count31 += 1
                i += 1

            if i == len(in31) and 0 < count31 < count42:
                total += 1

    return total

total = solve2()
print(total)