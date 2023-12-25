
dirs = [(0,1), (0,-1), (1,0), (-1,0)]
rightPipes = ['-','7','J']
leftPipes = ['-','F','L']
upPipes = ['|','F','7']
downPipes = ['|','J','L']

pipeDirs = {
	(1,0)  : rightPipes,
	(-1,0) : leftPipes,
	(0,1)  : downPipes,
	(0,-1) : upPipes
}

validDirs = {
	'-' : [(1,0), (-1,0)],
	'|' : [(0,1), (0,-1)],
	'7' : [(-1,0), (0,1)],
	'F' : [(1,0), (0,1)],
	'L' : [(0,-1), (1,0)],
	'J' : [(-1,0), (0,-1)],
	'S' : dirs
}

visited = {}

def find_s(data):
	for y, line in enumerate(data):
		for x, c in enumerate(line):
			if c == ('S'):
				return x,y

def findPipes(data, x,y):
	goto = []
	currPipe = data[y][x]

	for dxy in validDirs[currPipe]:
		pipes = pipeDirs[dxy]

		dx,dy = dxy
		newx, newy = x+dx, y+dy
		if not 0 <= newx < len(data[0]) or not 0 <= newy < len(data):
			continue

		
		newPipe = data[newy][newx]
		if newPipe in pipes or newPipe == 'S':
			goto.append((newx,newy))

	return goto



def part1(data):
	global visited

	# find the S
	sx,sy = find_s(data)
	
	# identify which two directions the loop starts in
	visited = {0:(sx,sy)}
	
	points = findPipes(data,sx,sy)
	x,y = points[0]

	count = 1
	while x != sx or y != sy:
		count += 1
		visited[count] = (x,y)

		points = findPipes(data, x,y)

		#print(f'{count} - ({x}, {y}) - {points}')

		for point in points:
			if point not in visited.values() or (point == (sx,sy) and count > 2):
				x,y = point
				break
	
	return count // 2


def part2(data):
	global visited

	count = 0

	for y, line in enumerate(data):
		for x, c in enumerate(line):
			if (x,y) in visited.values(): continue
			
			loopHits = 0
			
			# up
			for i in range(y, 0, -1):
				if (x,i) in visited.values():
					loopHits += 1
					break

			# down
			for i in range(y, len(data)):
				if (x,i) in visited.values():
					loopHits += 1
					break

			# left
			for i in range(x, 0, -1):
				if (i,y) in visited.values():
					loopHits += 1
					break
				



	print(len(visited))

