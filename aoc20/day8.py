
with open('input8.txt') as file:
    data = file.readlines()
    data = [ line.strip() for line in data ]

acc = 0
line = 0
instructions = []

currentInstruction = data[line]
while str(line)+currentInstruction not in instructions:
    instructions.append(str(line)+currentInstruction)

    currentInstruction = currentInstruction.split(' ')
    cmd = currentInstruction[0]
    num = currentInstruction[1]
    if num[0] == '+':
        num = int(num[1:])
    else:
        num = int(num)

    if cmd == 'acc':
        acc += num
        line += 1

    elif cmd == 'jmp':
        line += num

    elif cmd == 'nop':
        line += 1

    currentInstruction = data[line]

print(acc)

# part 2

def get_acc():
    acc = 0
    line = 0
    instructions = []

    currentInstruction = data[line]
    while str(line)+currentInstruction not in instructions:
        instructions.append(str(line)+currentInstruction)

        currentInstruction = currentInstruction.split(' ')
        cmd = currentInstruction[0]
        num = currentInstruction[1]
        if num[0] == '+':
            num = int(num[1:])
        else:
            num = int(num)

        if cmd == 'acc':
            acc += num
            line += 1

        elif cmd == 'jmp':
            line += num

        elif cmd == 'nop':
            line += 1

        if line >= len(data):
            return True, acc

        currentInstruction = data[line]

    return False, acc

acc = 0
for i in range(len(data)):
    i = len(data) - i - 1

    if 'jmp' in data[i]:
        data[i] = data[i].replace('jmp', 'nop')

        found, acc = get_acc()

        if found:
            print(acc)
            break

        else:
            data[i] = data[i].replace('nop', 'jmp')
