def get_num(response):
    questions = []

    for char in response:
        if char not in questions:
            questions.append(char)

    return len(questions)
   

with open('input6.txt') as file:
    data = file.readlines()
    data = [ line.strip() for line in data ]

sum = 0
currentGroup = ''
for line in data:
    if line != '':
        currentGroup += line

    else:
        sum += get_num(currentGroup)
        currentGroup = ''

sum += get_num(currentGroup)

print(sum)

def get_num_everyone(responses):
    questions = []

    for char in responses[0]:
        inAll = True

        for line in responses:
            if char not in line:
                inAll = False
        
        if inAll and char not in questions:
            questions.append(char)

    return len(questions)

sum = 0
currentGroup = []

for line in data:
    if line != '':
        currentGroup.append(line)
    
    else:
        sum += get_num_everyone(currentGroup)
        currentGroup = []

sum += get_num_everyone(currentGroup)

print(sum)