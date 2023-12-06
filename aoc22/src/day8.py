
def part1(data):
	h,w = len(data), len(data[0])

	total = 0
	for y in range(h):
		for x in range(w):
			tree = data[y][x]
			
			success = [1,1,1,1]

			for dx in range(x):
				if data[y][dx] >= tree:
					success[0] = 0
					break

			for dx in range(x+1, w):
				if data[y][dx] >= tree:
					success[1] = 0
					break

			for dy in range(y):
				if data[dy][x] >= tree:
					success[2] = 0
					break

			for dy in range(y+1, h):
				if data[dy][x] >= tree:
					success[3] = 0
					break
			
			if 1 in success:
				total += 1

	return total



def part2(data):
	h,w = len(data), len(data[0])

	bestScore = 0
	for y in range(h):
		for x in range(w):
			tree = int(data[y][x])
			trees = [0,0,0,0]

			for dx in range(x-1, -1, -1):
				trees[0] += 1
				if int(data[y][dx]) >= tree:
					break 
			
			for dx in range(x+1, w):
				trees[1] += 1
				if int(data[y][dx]) >= tree:
					break 

			for dy in range(y-1, -1, -1):
				trees[2] += 1
				if int(data[dy][x]) >= tree:
					break 
			
			for dy in range(y+1, h):
				trees[3] += 1
				if int(data[dy][x]) >= tree:
					break 
			
			a,b,c,d = trees
			score = a*b*c*d
			bestScore = max(bestScore, score)
	
	return bestScore


