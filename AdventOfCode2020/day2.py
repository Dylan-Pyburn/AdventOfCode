import csv

# part 1
with open('input2.csv') as data:
    reader = csv.reader(data, delimiter=' ')

    validCount = 0
    for row in reader:
        positions, letter, pw = row[0], row[1][0], row[2]

        # find the range
        # 'a-b'
        i = positions.index('-')
        lower = int( positions[:i] )
        upper = int( positions[i+1:] ) 
        
        count = 0
        for char in pw:
            if char == letter:
                count += 1

        if count >= lower and count <= upper:
            validCount += 1

print(validCount)

# part 2
with open('input2.csv') as data:
    reader = csv.reader(data, delimiter=' ')

    validCount = 0
    for row in reader:
        positions, letter, pw = row[0], row[1][0], row[2]

        # find the range
        # 'a-b'
        i = positions.index('-')
        lower = int( positions[:i] )
        upper = int( positions[i+1:] ) 
        
        count = 0
        first = pw[lower-1] == letter
        last = pw[upper-1] == letter
        
        if (first and not last) or (last and not first):
            validCount += 1

print(validCount)
