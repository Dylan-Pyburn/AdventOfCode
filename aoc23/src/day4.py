
def part1(data):
	total = 0

	for line in data:
		line = line.split(',')
		a,b = line[0].split('-'), line[1].split('-')

		a1,a2 = int(a[0]), int(a[1])
		b1,b2 = int(b[0]), int(b[1])

		if a1 <= b1 and a2 >= b2 or b1 <= a1 and b2 >= a2:
			total += 1

	return total 


def part2(data):
	total = 0

	for line in data:
		line = line.split(',')
		a,b = line[0].split('-'), line[1].split('-')

		a1,a2 = int(a[0]), int(a[1])
		b1,b2 = int(b[0]), int(b[1])

		if a1 <= b1 <= a2 or b1 <= a1 <= b2:
			total += 1

	return total 


