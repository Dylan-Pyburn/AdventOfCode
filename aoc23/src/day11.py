
def getEmptyRows(data):
	emptyRows = []
	for i in range(len(data)):
		if "#" not in data[i]:
			emptyRows.insert(0,i)
	return emptyRows

def getEmptyCols(data):
	emptyCols = [i-1 for i in range(len(data[0]),0,-1)]
	for i in range(len(data[0])):
		for j in range(len(data)):
			if data[j][i] == '#':
				if i in emptyCols:
					emptyCols.remove(i)
	return emptyCols

def getAllGalaxies(data):
	galaxies = [(r,c) for r in range(len(data)) for c in range(len(data[r]))
			if data[r][c] == '#']
	return galaxies


def part1(data):
	data = [list(line) for line in data]

	# check for empty row
	empty = getEmptyRows(data)
	for i in empty:
		data.insert(i, ['.']*len(data[0]))
	
	# empty columns
	empty = getEmptyCols(data)
	for i in empty:
		for row in data:
			row.insert(i,'.')
	
	# find all pairs
	galaxies = getAllGalaxies(data)

	# finally, for each pair find the distance
	total = 0
	for i in range(len(galaxies)):
		ra,ca = galaxies[i]

		for j in range(i+1, len(galaxies)):
			rb,cb = galaxies[j]
			total += abs(rb-ra) + abs(cb-ca)

	return total


def part2(data):
	emptyRows = getEmptyRows(data)
	emptyCols = getEmptyCols(data)
	galaxies  = getAllGalaxies(data)

	total = 0
	for i in range(len(galaxies)):
		for j in range(i+1, len(galaxies)):
			ra,ca = galaxies[i]
			rb,cb = galaxies[j]

			subtotal = abs(cb-ca) + abs(rb-ra)
			for row in emptyRows:
				if min(ra, rb) < row < max(ra, rb):
					subtotal += 999999
			for col in emptyCols:
				if min(ca, cb) < col < max(ca, cb):
					subtotal += 999999
			total += subtotal
		

	return total








