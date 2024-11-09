
def get_row(passport):
    lower = 0
    upper = 127
    for i in range(6):
        half = (lower + upper) // 2
        if passport[i] == 'F':
            upper =half
        
        elif passport[i] == 'B':
            lower = half + 1

    if passport[6] == 'F': 
        return lower

    else:
        return upper

def get_col(passport):
    lower = 0
    upper = 7
    for i in range(2):
        half = (upper + lower) // 2
        if passport[i] == 'R':
            lower = half + 1
        else:
            upper = half

    if passport[2] =='R':
        return upper
    else:
        return lower


seats = []
with open('input5.txt') as file:
    data = file.readlines()
    data = [ line.strip() for line in data ]

    largest = 0
    for passport in data:
        row = get_row(passport[:7])
        col = get_col(passport[7:])

        val = row * 8 + col
        seats.append(val)

print(max(seats))

# part 2
mySeats = []
for seat in seats:
    if seat+1 not in seats and seat+2 in seats:
       print(seat+1)

