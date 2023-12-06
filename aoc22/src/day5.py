

def part1(data):
	data1 = []

	# find the blank line
	for i in range(len(data)):
		if not data[i] == '':
			data1.append(data[i])
		else:
			break

	# find the str idx for each stack
	cols = {}
	for x in data1[-1].split():
		cols[x] = data1[-1].index(x)

	# create the stacks from the input
	stacks = {x:[] for x in cols.keys()}
	for line in data1[:-1]:
		for x,y in cols.items():
			if line[y] != ' ':
				stacks[x].insert(0, line[y])

	# move the stacks
	for j in range(i+1, len(data)):
		line = data[j].split()
		n, a, b = int(line[1]), line[3], line[5]

		for _ in range(n):
			stacks[b].append(stacks[a].pop())


	# read the top of the stacks
	ans = [s[-1] for s in stacks.values()]

	return ''.join(ans)



def part2(data):
	data1 = []

	# find the blank line
	for i in range(len(data)):
		if not data[i] == '':
			data1.append(data[i])
		else:
			break

	# find the str idx for each stack
	cols = {}
	for x in data1[-1].split():
		cols[x] = data1[-1].index(x)

	# create the stacks from the input
	stacks = {x:[] for x in cols.keys()}
	for line in data1[:-1]:
		for x,y in cols.items():
			if line[y] != ' ':
				stacks[x].insert(0, line[y])

	# move the stacks
	for j in range(i+1, len(data)):
		line = data[j].split()
		n, a, b = int(line[1]), line[3], line[5]

		s = [stacks[a].pop() for _ in range(n)]
		s.reverse()
		for x in s:
			stacks[b].append(x)


	# read the top of the stacks
	ans = [s[-1] for s in stacks.values()]

	return ''.join(ans)
