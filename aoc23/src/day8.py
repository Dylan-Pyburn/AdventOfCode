from math import lcm


def get_steps_and_nodes(data):
	steps = data[0]
	data = data[2:]

	nodes = {}
	for line in data:
		node = line.split(' = ')[0]
		a,b = line.split()[2:4]
		a = a[1:-1]
		b = b[:-1]
		nodes[node] = (a,b)

	return steps, nodes

def part1(data):
	steps, nodes = get_steps_and_nodes(data)

	curr = 'AAA'
	total = 0
	while curr != 'ZZZ':
		for step in steps:
			if step == 'L':
				curr = nodes[curr][0]
			else:
				curr = nodes[curr][1]
			total += 1
			if curr == 'ZZZ':
				break
			
				
	return total



def part2(data):
	steps, nodes = get_steps_and_nodes(data)

	currs = [node for node in nodes.keys() if node.endswith('A')]

	totals = []
	for curr in currs:
		total = 0
		while not curr.endswith('Z'):
			for step in steps:
				if step == 'L':
					curr = nodes[curr][0]
				else:
					curr = nodes[curr][1]
				total += 1
				if curr.endswith('Z'):
					break
		totals.append(total)

	return lcm(*totals)






