with open('input16.txt') as file:
    data = file.readlines()
    data = [ line.strip() for line in data ]
    fields, tickets = [], []

    for line in data:
        if line == '':
            continue
        elif 'or' in line:
            fields.append(line)
        elif ',' in line:
            tickets.append(line)

def get_ranges():
    ranges = {}
    for line in fields:
        line = line.split(': ')
        field = line[0]

        line = line[1].split(' or ')
        A,B  = line[0].split('-'), line[1].split('-')
        upper = (int(A[0]), int(A[1]))
        lower = (int(B[0]), int(B[1]))

        ranges[field] = (upper, lower)

    return ranges

def find_invalids():
    ranges = get_ranges()
    invalidNums = []
    validTickets = []

    for line in tickets:
        line = line.split(',')
        ticket = [ int(num) for num in line ]

        validTicket = True
        for num in ticket:
            validNum = False
            for field, r in ranges.items():
                a,b,c,d = r[0][0], r[0][1], r[1][0], r[1][1]
                if num in range(a, b+1) or num in range(c,d+1):
                    validNum = True
                    break
            if not validNum:
                invalidNums.append(num)
                validTicket = False
        if validTicket and ticket not in validTickets:
            validTickets.append(ticket)

    return sum(invalidNums), validTickets

num, validTickets = find_invalids()
print(num)

# part 2


def determine_fields():
    ranges = get_ranges()
    validRanges = {}

    for field, r in ranges.items():
        validRanges[field] = []
        a1, b1 = r[0][0], r[0][1]
        a2,b2 = r[1][0], r[1][1]

        for i in range(len(validTickets[0])):
            found = True
            for ticket in validTickets:
                num = ticket[i]
                if a1<=num<=b1 or a2<=num<=b2:
                    continue
                else:
                    found= False
                    break
            if not found:
                continue
            else:
                validRanges[field].append(i)

    solved = []
    solvedFields = {}
    for i in range(len(fields)):
        for j,k in validRanges.items():
            if len(k) == i:
                for num in k:
                    if num not in solved:
                        solved.append(num)
                        solvedFields[j] = num

    total = 1
    for i,j in solvedFields.items():
        if 'departure' in i:
            total *= validTickets[0][j]

    return total

print(determine_fields())
    
