from collections import defaultdict
from itertools import combinations as comb

def parse(data):
	locations = defaultdict(list)
	for row in range(len(data)):
		for col in range(len(data[0])):
			if data[row][col] != '.':
				locations[data[row][col]].append((row, col))
	return locations


def gen_nodes(A,B, rows, cols, p2=False):
	dr		= A[0] - B[0]
	dc		= A[1] - B[1]

	nodes = []
	for r,c in [A,B]:
		for d in [1,-1]:

			nr, nc = r,c
			while 0 <= nr < rows and 0 <= nc < cols:
				nr = nr + d*dr
				nc = nc + d*dc
				if (nr, nc) != A and (nr, nc) != B:
					nodes.append((nr, nc))
	
				if not p2: 
					break

	return nodes


def process(data, p2=False):
	data = [ list(line) for line in data ]
	locations = parse(data)

	for freq, locs in locations.items():
		for A,B in comb(locs, 2):
			nodes = gen_nodes(A,B, len(data), len(data[0]), p2)
			
			for row, col in nodes:
				if 0 <= row < len(data) and 0 <= col < len(data[0]):
					data[row][col] = '#'
		
	return data


#====================================================================

def part1(data):
	data = process(data)
	
	return sum(row.count('#') for row in data)
	
#--------------------------------------------------------------------

def part2(data):
	data = process(data, p2=True)
		
	return sum(len(row) - row.count('.') for row in data)

