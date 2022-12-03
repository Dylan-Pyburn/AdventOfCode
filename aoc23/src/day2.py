import sys


def part1(data):
	total = 0

	vals = {'A':0, 'X':1, 'B':1, 'Y':2, 'C':2, 'Z':3}

	# key is my choice, val is arr whose indices are 
	# points i get, given opp's choice
	points = {
		'X' : [3, 0, 6],
		'Y' : [6, 3, 0],
		'Z' : [0, 6, 3]
	}	
	
	for line in data:
		if line == '': continue

		line = line.split(' ')
		opp, me = line[0], line[1]

		total += vals[me] + points[me][vals[opp]]

	return total
	


def part2(data):
	total = 0

	# ABC: keys are opp choice, vals are idx into a val for points dict
	# XYZ: values are points earned for loss, tie, win
	vals = {
		'A':0, 'B':1, 'C':2,
		'X':0, 'Y':3, 'Z':6
	}

	# keys: loss, tie, win
	# val: list whose items are points won for playing the shape required
	#      to force the given outcome (indexed by vals[opp])	
	points = {
		'X' : [3, 1, 2],
		'Y' : [1, 2, 3],
		'Z' : [2, 3, 1]
	}	
	
	for line in data:
		if line == '': continue

		line = line.split(' ')
		opp, me = line[0], line[1]

		total += vals[me] + points[me][vals[opp]]

	return total




#################################################
##	             MAIN		       ##
#################################################

def read_input(day):
	fname = f'src/input{day}'
	with open(fname, 'r') as file:
		data = [line.rstrip() for line in file.readlines()]
	return data


if __name__ == '__main__':
	try:
		args 	= sys.argv[1:]
		day 	= int(args[0])
		data	= read_input(day)		
		
		print(f'Part 1: {part1(data)}')
		print(f'Part 2: {part2(data)}')

	
	except ValueError:
		print("Run the program with an integer")
	except FileNotFoundError:
		print(f'input file does not exist: input{day}')	


