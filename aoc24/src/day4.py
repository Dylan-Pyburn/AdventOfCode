
def find_xmas(data, x, y, dx, dy):
	if dx == 0 and dy == 0: 
		return False

	for C in 'XMAS':
		if not (0 <= x < len(data) and 0 <= y < len(data)):
			return False

		if not data[y][x] == C:
			return False

		x = x + dx
		y = y + dy

	return True


def part1(data):
	count = 0

	for y in range(len(data)):
		for x in range(len(data[y])):
			
			for dy in range(-1, 2):
				for dx in range(-1, 2):
					if find_xmas(data, x, y, dx, dy):
						count += 1

	return count

#====================================================================

def part2(data):
	# find all 'A's not on the edge
	A = []
	for y in range(1, len(data)-1):
		for x in range(1, len(data[y])-1):
			if data[y][x] == 'A':
				A.append((x,y))

	# check all the 'A's for X-MAS
	possible = ['MAS', 'SAM']
	count = 0
	for x,y in A:
		pos = data[y+1][x-1] + data[y][x] + data[y-1][x+1]
		neg = data[y-1][x-1] + data[y][x] + data[y+1][x+1]

		if pos in possible and neg in possible:
			count += 1

	return count

	
