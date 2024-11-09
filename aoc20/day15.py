with open('input15.txt') as file:
    data = file.readlines()
    data = data[0].split(',')
    data = [int(num) for num in data]
    original = data.copy()
    

def play_memory_game():

    originalSize = len(data)
    for i in range(originalSize-1,2019):
        num = data[i]
        if num not in data[:i]:
            newNum = 0
        else:
            newNum = 0
            for j in range(len(data)-1):
                k = len(data)-1 -j -1
                if data[k] == num:
                    newNum = i-k
                    break

        data.append(newNum)

    return data[-1]

print(play_memory_game())

data = original.copy()
def play_memory_game_efficienct():
    mem = {}

    for i in range(len(data)-1):
        num = data[i]
        mem[num] = i

    for i in range(len(data)-1, 30000000-1):
        num = data[i]

        if num not in mem:
            data.append(0)
            mem[num] = i

        else:
            j = mem[num]
            newNum = i-j
            mem[num] = i
            data.append(newNum)

    return data[-1]

print(play_memory_game_efficienct())
    
