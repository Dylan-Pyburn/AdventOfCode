from collections import deque
import copy
import heapq

class Grid:

	def __init__(self, num, cols=50, rows=50, init_x=1, init_y=1, goal_x=31, goal_y=39):
		self.num		= num
		self.rows 		= rows
		self.cols 		= cols
		self.goal_x		= goal_x
		self.goal_y		= goal_y
		self.grid 		= []
		self.adjacent	= []
		self.path		= [(init_x,init_y)]

		self._init_grid(init_x, init_y, goal_x, goal_y)

	def _init_grid(self, init_x, init_y, goal_x, goal_y):
		grid = [['' for _ in range(self.cols)] for _ in range(self.rows)]
	
		for row in range(self.rows):
			for col in range(self.cols):
				val = col*col + 3*col +	2*col*row + row + row*row + self.num
				val = bin(val).count('1')
				grid[row][col] = '.' if val % 2 == 0 else '#'
		
		grid[init_y][init_x]	= 'O'
		grid[goal_y][goal_x]	= 'X'
		self.grid				= grid
		self.adjacent			= self.get_adjacent()

	
	def __repr__(self):
		return f'<Grid> [{self.length}]' #+ '{self.tail} {self.path}'

	def __str__(self):
		ret = '   '+f' '.join(f'{n:<2}' for n in range(self.cols)) + '\n'
		for i in range(self.rows):
			ret+= f'{i:<2} ' + '  '.join(self.grid[i]) + '\n'
		return ret.rstrip()

	def __hash__(self):
		return hash(repr(self))

	def __eq__(self, other):
		return repr(self) == repr(other)

	@property
	def is_complete(self) -> bool:
		return self.tail == (self.goal_x, self.goal_y)

	@property
	def length(self):
		return len(self.path) - 1

	@property
	def tail(self):
		return self.path[-1]
		
	def is_valid_path_cell(self, x, y) -> bool:
		""" Check that (x,y) :
				- is in bounds
				- is not on the path
				- is not wall
				- is adjacent to the tail
		"""
		if not 0 <= x < self.cols or not 0 <= y < self.rows :
			return False
		if (x,y) in self.path:
			return False
		if self.grid[y][x] == '#':
			return False
		return True

	def get_adjacent(self):
		adjacent = []
		dirs = [(1,0), (-1,0), (0,1), (0,-1)]
		
		x, y = self.tail
		for dx, dy in dirs :
			cell = (x+dx, y+dy)
			if self.is_valid_path_cell(*cell):
				adjacent.append(cell)
		return adjacent

	def extend_path(self, x, y) -> bool:
		if self.is_valid_path_cell(x, y):
			self.grid[y][x] = 'O'
			self.path.append((x,y))
			self.adjacent = self.get_adjacent()
			return True
		return False


''' Use dijkstra to return a grid with a shortest path'''
def shortest_path(grid):
	distances	= {grid.tail : 0}
	pq			= [(0, grid)]

	while pq:
		curr_len, curr_grid = heapq.heappop(pq)

		if curr_grid.is_complete:
			return curr_grid

		adjacent_cells = curr_grid.adjacent
		for cell in adjacent_cells:
			new_grid = copy.deepcopy(curr_grid)
			new_grid.extend_path(*cell)

			if new_grid.tail not in distances or new_grid.length < distances[new_grid.tail]:
				distances[new_grid.tail] = new_grid.length
				heapq.heappush(pq, (new_grid.length, new_grid))

	# no path found
	return None


''' perform basic bfs to return all unique cells that can be visited in X steps, including start'''
def bfs(initial_grid, step_limit=50):
	seen = set(initial_grid.tail)
	
	grids = [initial_grid]
	while grids:
		curr_grid		= grids.pop()
		
		if curr_grid.length+1 > step_limit:
			continue	

		adjacent		= curr_grid.adjacent
		for cell in adjacent:
			new_grid = copy.deepcopy(curr_grid)
			new_grid.extend_path(*cell)
			seen.add(new_grid.tail)
			grids.append(new_grid)
	
	return len(seen)
			


def part1(data):
	num = int(data[0])
	initial_grid = Grid(num, 50,50, 1, 1, 31,39)
	res = shortest_path(initial_grid)

	# print(''*(res.cols+1))
	# print(res)
	# print(''*(res.cols+1))
	return res.length



def part2(data):
	num = int(data[0])
	initial_grid = Grid(num, 50,50, 1, 1, 31,39)

	return bfs(initial_grid, 50)


