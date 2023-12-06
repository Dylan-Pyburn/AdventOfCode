import sys


def part1(data):
	max = 0
	curr = 0

	data.append('')
	for line in data:
		if line == '':
			if curr > max: max = curr
			curr = 0
		else:
			curr += int(line)

	return max



def part2(data):
	vals = []
	curr = 0
	
	
	for line in data:
		if line  == '':
			vals.append(curr)
			curr = 0
		else:
			curr += int(line)

	vals = sorted(vals)
	total = vals[-1] + vals[-2] + vals[-3]
	return 	total


