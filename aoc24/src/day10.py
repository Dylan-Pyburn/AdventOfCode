
def parse(data):
	return [ [int(n) for n in row] for row in data ]

#====================================================================

dirs = [(-1,0), (1,0), (0,-1), (0,1)]

MEM = set()
def score(data, row, col, val=0):

	if val == 9:
		MEM.add((row,col))

	rows, cols = len(data), len(data[0])
	check = []
	for dr, dc in dirs:
		r = row + dr
		c = col + dc
		if 0<=r<rows and 0<=c<cols and data[r][c] == val+1:
			check.append((r,c, data[r][c]))

	for r, c, v in check:
		score(data, r, c, v)

	return len(MEM)
		
def part1(data):
	global MEM
	data = parse(data)
	
	total = 0
	for row in range(len(data)):
		for col in range(len(data[row])):
			if data[row][col] == 0:
				MEM.clear()
				total += score(data, row, col)

	return total

#--------------------------------------------------------------------

def score2(data, row, col, val=0):

	if val == 9:
		return 1

	rows, cols = len(data), len(data[0])
	check = []
	for dr, dc in dirs:
		r = row + dr
		c = col + dc
		if 0<=r<rows and 0<=c<cols and data[r][c] == val+1:
			check.append((r,c, data[r][c]))


	total = 0
	for r, c, v in check:
		total += score2(data, r, c, v)

	return total
		
def part2(data):
	data = parse(data)

	total = 0
	for row in range(len(data)):
		for col in range(len(data[row])):
			if data[row][col] == 0:
				total += score2(data, row, col)

	return total


