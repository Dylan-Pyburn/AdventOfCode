
def part1(data):

	total = 0
	
	for d in data:
		digits = []
		for c in d:
			if c.isdigit():
				digits.append(int(c))

		total += digits[0]*10 + digits[-1]
	
	return total



def part2(data):
	total = 0

	for line in data:
		digits = []
		
		for i,c in enumerate(line):
			if c.isdigit():
				digits.append(int(c))
			else:
				for j,n in enumerate(['one','two','three','four','five','six','seven','eight','nine']):
					if line[i:].startswith(n):
						digits.append(int(j+1))
	
		total += digits[0]*10 + digits[-1]

	return total



