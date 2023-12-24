
dirs = [(0,1), (0,-1), (1,0), (-1,0)]
rightPipes = ['-','7','J']
leftPipes = ['-','F','L']
upPipes = ['|','F','7']
downPipes = ['|','J','L']


def part1(data):
	# find the S
	sx,sy = 0,0
	for y, line in enumerate(data):
		for x, c in enumerate(line):
			if c == ('S'):
				sx,sx = x,y
	
	# identify which two directions the loop starts in
	for dx,dy in dirs:
		newx, newy = sx+dx, sy+dy
		pipe = data[newy][newx]

		if dx == 1:
			if pipe in rightPipes:


	




def part2(data):
	pass


