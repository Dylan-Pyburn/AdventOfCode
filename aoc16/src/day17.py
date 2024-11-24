from hashlib import md5
	
DIR_MAP			= {0:'U', 1:'D', 2:'L', 3:'R'}
DIRS			= {'U':(0,1), 'D':(0,-1), 'L':(-1,0), 'R':(1,0)}

#====================================================================

def get_code(salt, length=4):
	bcode		= bytes(salt, 'utf-8')
	return md5(bcode).hexdigest()[:length]

def is_valid_cell(cell, rows, cols):
	x, y = cell
	return ( 0 <= x < cols ) and ( 0 <= y < rows)

def get_next_cells(salt, curr, rows, cols):
	possible		= {}

	for i,c in enumerate(get_code(salt)):
		dx,dy		= DIRS[DIR_MAP[i]]
		next_cell	= (curr[0]+dx, curr[1]+dy)
		if int(c, 16) > 10 and is_valid_cell(next_cell, rows, cols):
			possible[DIR_MAP[i]] = next_cell
	
	return possible
			
#--------------------------------------------------------------------

def traverse(path, curr, goal, rows, cols, minmax):
	''' Return the shortest or longest path.
			- minmax = min -> shortest
			         = max -> longest
	'''
	if curr == goal:
		return path

	possible = get_next_cells(path, curr, rows, cols)
	paths = {}
	for d, cell in possible.items():
		new_path = traverse(path+d, cell, goal, rows, cols, minmax)
		if new_path != '':
			paths[cell] = new_path

	if len(paths) == 0:
		return ''

	return minmax(paths.values(), key=lambda x : len(x))

#====================================================================

def solve(data, minmax):
	assert minmax in [min, max]

	passcode		= data[0]
	rows, cols		= 4,4
	start			= (0,rows-1)	# top left
	goal			= (cols-1,0)	# bottom right
	
	res = traverse(passcode, start, goal, rows, cols, minmax)
	return res.removeprefix(passcode)

#====================================================================

def part1(data):
	return solve(data, min)

def part2(data):
	return len(solve(data, max))


