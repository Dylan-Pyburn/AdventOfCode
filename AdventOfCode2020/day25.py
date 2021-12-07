with open('input25.txt') as file:
    data = file.readlines()
    cardKey = int( data[0].strip() )
    doorKey = int( data[1].strip() )

print(cardKey, doorKey)

cardCount = 0
x = 1
while x != cardKey:
    cardCount += 1
    x = (x*7) % 20201227

key = 1
for _ in range(cardCount):
    key = (key*doorKey) % 20201227

print(key)

# part 2