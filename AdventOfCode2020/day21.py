with open('input21.txt') as file:
    data = file.readlines()
    data = [line.strip() for line in data]

# split all entries into the ingredients and the allergens
# tuple of form ([ingredients], [allergens])
foods = []
for i in range(len(data)):
    line = data[i]
    x = line.index('contains')
    
    ingredients = line[:x-1].split()
    allergens = line[x+9:-1].split(', ')
    foods.append((ingredients, allergens))

# loop through the ingredients and allergens.
# when an allergen only has one poossiblity,
# add it to solved
unsolved = {}
solved ={}
for i in range(len(foods)):
    if len(foods[i][1]) == 1:
        curr = foods[i][1][0]

        if curr not in solved:
            indxs = []
            for j in range(len(foods)):
                if curr in foods[j][1] and i != j:
                    indxs.append(j)
            
            possible = foods[i][0]
            for k in indxs:
                both = []
                I = foods[k][0]
                for f in I:
                    if f in possible:
                        both.append(f)
                possible = both.copy()

            if len(possible) == 1:
                solved[curr] = possible[0]
            else:
                unsolved[curr] = possible.copy()

# if an allergen has multiple possibilities,
# continue to loop through until everything
# has been solved
while len(unsolved) > 0:
    stillUnsolved = {}
    for k in unsolved.keys():
        possible = []

        for v in unsolved[k]:
            if v not in solved.values():
                possible.append(v)
        
        if len(possible) == 1:
            solved[k] = possible[0]
        else:
            stillUnsolved[k] = possible.copy()
    unsolved = stillUnsolved

# count up the number of times the safe
# ingredients occur
count = 0
for ingredients, allergens in foods:
    for i in ingredients:
        if i not in solved.values():
            count += 1

print(count)

# part 2

# of the ingredients with alergens,
# sort the allergens, and then make the
# canonical bad ingredient with the
# corresponding bad ingredients
badIngredients = []
for i in solved.keys():
    badIngredients.append(i)
badIngredients.sort()

canonical = ''
for BI in badIngredients:
    canonical += solved[BI] + ','

print(canonical[:-1])

