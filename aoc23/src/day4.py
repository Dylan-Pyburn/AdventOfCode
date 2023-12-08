
def part1(data):
	
	total = 0

	for line in data:
		line = line.split(':')[1]
		winning, given = line.strip().split('|')

		winning = [w.strip() for w in winning.split()]
		given = [g.strip() for g in given.split()]

		points = 0
		for g in given:
			if g in winning:
				points = 1 if points == 0 else points * 2
		total += points

	return total


originals = {}
numCopies = {}

def count_copies(i):

	# check if card i has already been memoized
	if i in numCopies:
		return numCopies[i]

	# base case : no more cards won, just return 1 for the original
	if len(originals[i]) == 0:
		numCopies[i] = 1
		return 1
	
	# recursive case : add the totals for all the cards won plus 1 for the original
	else:
		count = 1
		for c in originals[i]:
			count += count_copies(c)
		numCopies[i] = count
		return count


def part2(data):
	data = [ d.strip().split(':')[1].strip().split('|') for d in data ]
	
	winning = [d[0].split() for d in data]
	given = [d[1].split() for d in data]


	# find the copies that each original card finds
	for i in range(len(data)):

		numMatches = 0
		for w in winning[i]:
			if w in given[i]:
				numMatches += 1

		originals[i] = [ i+n+1 for n in range(numMatches)]

	# count all the copies for each original
	count = 0
	for i in originals.keys():
		count += count_copies(i)

	return count



