
def parse(data):
	data = [line.split() for line in data]
	l1 = sorted([int(a) for a,_ in data])
	l2 = sorted([int(b) for _,b in data])
	
	return l1,l2

def part1(data):
	l1,l2 = parse(data)

	total = 0
	for i in  range(len(l1)):
		total += abs(l1[i] - l2[i])

	return total


def solve2_fast(data):
	'''fast but only works if there are no dupes in l1'''
	l1,l2 = parse(data)

	assert len(l1) == len(set(l1))

	total = 0
	i,j = 0,0

	while i < len(l1) and j < len(l2):
		
		if l1[i] == l2[j]:
			total += l1[i]
			j+=1

		elif l1[i] < l2[j]:
			i += 1

		elif l1[i] > l2[j]:
			j += 1

	return total
	

def solve2(data):
	l1,l2 = parse(data)

	total = 0
	seen = {}
	for val in l1:
		if not val in seen:
			seen[val] = l2.count(val)

		total += val * seen[val]

	return total


def part2(data):

	return solve2_fast(data)


