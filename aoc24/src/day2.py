
def parse(data):
	return [ [int(x) for x in line.split()]  for line in data]


def is_safe(report):
	diffs = [report[i] - report[i+1] for i in range(len(report)-1)]

	if not (all(d<0 for d in diffs) or all(d>0 for d in diffs)):
		return False

	if not all( 1 <= abs(d) <= 3 for d in diffs):
		return False

	return True



def part1(data):
	data = parse(data)
	
	total = 0
	for line in data:
		if is_safe(line):
			total += 1

	return total
	

def part2(data):
	data = parse(data)

	total = 0
	for line in data:
		if is_safe(line):
			total += 1

		else:
			for i in range(len(line)):
				if is_safe(line[:i] + line[i+1:]):
					total += 1
					break

	return total


