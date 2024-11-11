
def part1(data):
	
	data = [ line.split() for line in data ]
	data = [ [int(n) for n in line] for line in data]
	
	count = 0
	for line in data:
		line.sort()
		if line[0] + line[1] > line[2]:
			count += 1
	
	return count


def part2(data):
	data = [ line.split() for line in data ]
	data = [ [int(n) for n in line] for line in data]
	
	count = 0

	for col in range(len(data[0])):
		for row in range(0,len(data),3):
		
			sides = [data[row][col], data[row+1][col], data[row+2][col]]
			sides.sort()
			if sides[0] + sides[1] > sides[2]:
				count += 1
		
	return count
		
