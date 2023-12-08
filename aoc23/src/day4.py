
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




def part2(data):
	

	data = [ d.strip().split(':')[1].strip().split('|') for d in data ]
	
	winning = [d[0].split() for d in data]
	given = [d[1].split() for d in data]

	copiesWon = {}

	# find the copies that each original card finds
	for i in range(len(data)):

		numMatches = 0
		for w in winning[i]:
			if w in given[i]:
				numMatches += 1

		copiesWon[i] = [ i+n+1 for n in range(numMatches)]

	# find the total number of cards won
	total = 0
	for i in range (len(data)):
		# add the original
		total += 1

		for c in copiesWon[i]:
			# increment total by the copied card and all of its copies
			total += len(copiesWon[c]) + 1
	
	return total
	


