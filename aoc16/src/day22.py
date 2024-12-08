
class Node:
	
	def __init__(self, size, used, avail):
		self.size		= int(size.rstrip('T'))
		self.used		= int(used.rstrip('T'))
		self.avail		= int(avail.rstrip('T'))

	def __repr__(self):
		return f'<{self.used:<3}/{self.size:>3}>'

def parse(data):

	rows, cols = 0, 0
	points, nodes = [], []
	for line in data[2:]:
		loc, size, used, avail, percent = line.split()
		_, x, y = loc.split('-')
		
		row = int(y.strip('y'))
		col = int(x.strip('x'))
		points.append((row, col))

		node = Node(size, used, avail)
		nodes.append(node)

		rows = max(rows, row+1)
		cols = max(cols, col+1)

	grid = [ [None for _ in range(cols)] for _ in range(rows) ]

	for point, node in zip(points, nodes):
		row, col = point
		grid[row][col] = node

	return grid


def avail_pairs(grid) -> list:
	rows, cols = len(grid), len(grid[0])
	
	pairs = set()
	for ra in range(rows):
		for ca in range(cols):
			for rb in range(rows):
				for cb in range(cols):
					A,B = grid[ra][ca], grid[rb][cb]
					
					if A == B or A.used == 0:
						continue
					if A.used <= B.avail:
						pairs.add(((ra,ca),(rb,cb)))
	return pairs
	

#====================================================================

def part1(data):
	grid = parse(data)
	pairs = avail_pairs(grid)

	return len(pairs)
	

#--------------------------------------------------------------------

def max_avail(grid) -> int:
	max_data = 0
	for row in grid:
		for node in row:
			max_data = max(max_data, node.avail)
	return max_data

def min_wall(grid):
	min_data = 100
	ma = max_avail(grid)
	for row in range(len(grid)):
		for col in range(len(grid[0])):
			if grid[row][col].used > ma:
				min_data = min(min_data, col)
	return min_data

def find_empty(grid):
	for row in range(len(grid)):
		for col in range(len(grid[0])):
			if grid[row][col].used == 0:
				return (row, col)

def draw(grid, goal, empty):
	rows, cols = len(grid), len(grid[0])
	mavail = max_avail(grid)

	map = [ ['.' for _ in range(cols)] for _ in range(rows) ]
	map[0][0] = 'H'
	for row in range(rows):
		for col in range(cols):
			node = grid[row][col]
			if node.used > mavail:
				map[row][col] = '#'
			elif row == empty[0] and col == empty[1]:
				map[row][col] = '_'

	map[goal[0]][goal[1]] = 'G'

	print('='*50)
	for line in map:
		print(''.join(line))


def part2(data):
	grid = parse(data)
	rows, cols = len(grid), len(grid[0])
	goal = (0, len(grid[0])-1)
	empty = find_empty(grid)
	wall_min = min_wall(grid)
	total = 0

	# move _ so that we have
	# 0........._G
	total += empty[1] - wall_min + 1
	empty = (empty[0], wall_min-1)
	
	total += empty[0]
	empty = (0, 0)

	total += cols - wall_min - 1
	empty = (0, cols - wall_min - 1)

	# swap empty and goal
	total += 1
	goal = (0, goal[1]-1)
	empty = (0, empty[1]+1)

	# assuming something like:
	# 0.........G_
	# if will take 5 moves to move G one step left
	# so from this state
	total += goal[1] * 5

	return total






