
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

'''
Similar to the first solution (below). O(n) in the worst case that there is only one or no winning times.
In the best case, the first and last wins are close to the beginning and end
'''
def part2(data):

	times = data[0].split()[1:]
	dists = data[1].split()[1:]

	time = int(''.join(times))
	dist = int(''.join(dists))


	first = 0
	last = 0

	for t in range(1, time):
		dx = t * (time-t)
		if dx > dist:
			first = t
			break
	
	for t in range(time, 0, -1):
		dx = t * (time-t)
		if dx > dist:
			last = t
			break

	return last - first + 1

def part2_slow(data):

	times = data[0].split()[1:]
	dists = data[1].split()[1:]

	time = int(''.join(times))
	dist = int(''.join(dists))

	wins = 0

	for t in range(1, time):
		dx = t * (time-t)
		if dx > dist:
			wins += 1
			
		if dx <= dist and wins > 0:
			break
	
	return wins

