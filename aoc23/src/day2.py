

def part1(data):

	limits = {'red':12, 'green':13, 'blue':14}

	total = 0

	for i in range(len(data)):
		valid = True
		game = data[i].split(':')[1]

		balls = []
		rounds = game.split(';')
		for r in rounds:
			balls += [d.strip() for d in r.split(',')]

		# test the drawings
		for b in balls:
			val,color = b.split(' ')
			if int(val) > limits[color]:
				valid = False

		if valid:
			total += i+1

	return total


def part2(data):

	total = 0

	for line in data:
		game = line.split(':')[1]

		mins = {'red':0, 'blue':0, 'green':0}
		
		balls = []
		rounds = game.split(';')
		for r in rounds:
			balls += [d.strip() for d in r.split(',')]

		# find the min numbers
		mins = {'red':0, 'blue':0, 'green':0}
		for b in balls:
			val,color = b.split(' ')
			if int(val) > mins[color]:
				mins[color] = int(val)

		# get the power
		power = 1
		for val in mins.values():
			power *= val

		total += power

	return total


