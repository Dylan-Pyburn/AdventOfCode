
def parse(data):
	pass


def find_start(data):
	curr = (-1,-1)
	for row in range(len(data)):
		for col in range(len(data[0])):
			if data[row][col] == '^':
				curr = (row, col)

	return curr


dirs = {0:(-1,0), 1:(0,1), 2:(1,0), 3:(0,-1)}

def traverse(data):
	rows, cols = len(data), len(data[0])
	visited = set()

	curr_r, curr_c = find_start(data)
	curr_d = 0
	while True:
		visited.add((curr_r, curr_c))

		dr,dc = dirs[curr_d]
		new_r = curr_r + dr
		new_c = curr_c + dc

		if 0 <= new_r < rows and 0 <= new_c < cols:
			if data[new_r][new_c] == '#':
				curr_d  = (curr_d + 1) % 4
			else:
				curr_r, curr_c = new_r, new_c
		else:
			break

	return visited


def has_loop(data):
	rows, cols = len(data), len(data[0])
	visited = set()
	
	curr_r, curr_c = find_start(data)
	curr_d = 0
	while True:
		visited.add((curr_d, curr_r, curr_c))

		dr,dc = dirs[curr_d]
		new_r = curr_r + dr
		new_c = curr_c + dc

		if 0 <= new_r < rows and 0 <= new_c < cols:
			if data[new_r][new_c] == '#':
				curr_d  = (curr_d + 1) % 4
			else:
				curr_r, curr_c = new_r, new_c

			if (curr_d, new_r, new_c) in visited:
				return True
		else:
			break

	return False


#===================================================================

def part1(data):
	visited = traverse(data)

	return len(visited)

#--------------------------------------------------------------------

def part2(data):
	data = [ list(line) for line in data]
	start = find_start(data)
	count = 0

	for row in range(len(data)):
		for col in range(len(data[0])):
			if (row, col) == start or data[row][col] == '#':
				continue

			data[row][col] = '#'
			if has_loop(data):
				count += 1
			data[row][col] = '.'
			
	return count





