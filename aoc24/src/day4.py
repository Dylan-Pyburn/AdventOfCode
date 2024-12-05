from collections import defaultdict

def parse(data):
	pass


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

def count_all_mas(data):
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


def find_all_mas(data) -> list:
	''' Search for diagonal instances of "MAS".
		Return a dict whose keys are the locations of "A"s from "MAS"
			strings and whose values are the number of times that 
			location was found.
	'''
	counter = defaultdict(int)

	# start checking from each 'M'
	for y in range(len(data)):
		for x in range(len(data[y])):
			if data[y][x] != 'M':
				break

			# check in each direction
			for dx, dy in [(-1,-1), (1,-1), (-1,1), (1,1)]:
				x1, y1 = x, y
				# check for a match
				success = True
				for C in 'AS':
					x1 = x1 + dx
					y1 = y1 + dy
					if not (0 <= x1 < len(data) and 0 <= y1 < len(data[0])):
						success = False
						break
					if not data[y1][x1] == C:
						success = False
					if not success: break
					

				
				if success:
					counter[(x1-dx, y1-dy)] += 1
				
				# a match has been found. add location of the 'A' to counter

	return counter


def part2(data):

	return count_all_mas(data)
