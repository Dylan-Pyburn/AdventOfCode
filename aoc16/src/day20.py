
def parse(data):
	starts, ends = [], []
	for line in data:
		start, end = list(map(int, line.split('-')))
		starts.append(start)
		ends.append(end)

	return sorted(starts), sorted(ends)


def part1(data):
	
	starts, ends = parse(data)

	if starts[0] > 0:
		return 0

	for e in range(len(ends) - 1):
		start, end = starts[e+1], ends[e]

		if start - end > 1:
			break

	return end + 1




def part2(data):
	starts, ends = parse(data)
	first, last = starts.pop(0), ends.pop(-1)

	count = first
	count += 4294967295 - last

	for start, end in zip(starts, ends):
		if start - end > 1:
			count += start - end - 1

	return count

