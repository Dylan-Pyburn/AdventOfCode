
def getDifSeq(seq):
	difSeq = []
	for i in range(0, len(seq)-1):
		difSeq.append(seq[i+1] - seq[i])

	return difSeq

def solve(seq, front=False):

	difSeq = getDifSeq(seq)	
	
	# base case -- all differences are 0 now
	if all(s == 0 for s in seq):
		return 0
	
	# recursive case, return the amount that should be added
	# to the end of the next sequence up
	elif not front:
		return seq[-1] + solve(difSeq, front)
	else:
		return seq[0] - solve(difSeq, front)
		


def part1(data):
	
	data = [ [int(d) for d in line.split()] for line in data]
	
	total = 0
	
	for line in data:
		total += solve(line, False)

	return total


def part2(data):

	data = [ [int(d) for d in line.split()] for line in data]
	
	total = 0
	
	for line in data:
		total += solve(line, True)

	return total


