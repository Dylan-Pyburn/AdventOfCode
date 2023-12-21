
def part1(data):
	times = data[0].split()[1:]
	dists = data[1].split()[1:]

	times = [int(time) for time in times]
	dists = [int(dist) for dist in dists]

	total = 1

	for i in range(len(times)):
		time = times[i]
		dist = dists[i]

		wins = 0
		for t in range(1, time):
			dx = t * (time-t)
			if dx > dist:
				wins += 1
		if wins > 0:
			total *= wins
	
	return total


def part2(data):

	times = data[0].split()[1:]
	dists = data[1].split()[1:]

	time = int(''.join(times))
	dist = int(''.join(dists))

	wins = 0

	for t in range(1, time):
		dx = t * (time-t)
		if dx > dist:
			wins += 1
	
	return wins

