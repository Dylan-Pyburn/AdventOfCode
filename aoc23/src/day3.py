import sys


def part1(data):
	
	total = 0
	for line in data[:-1]:
		a,b = [], []
		for i in range(len(line)):
			if i < len(line) / 2:   a.append(line[i])
			else:			b.append(line[i])	
	
		# find the repeated char
		for c in a:
			if c in b: break

		# convert from ASCII to priority (as given in AOC problem)
		c = ord(c)
		total += c-96 if c >= 97 else c-38

	return total


def part2(data):

	total = 0
	for i in range(0, len(data)-1, 3):
		x,y,z = data[i], data[i+1], data[i+2]

		# find the repeated char
		for c in x:
			if c in y and c in z: break

		# convert from ASCII to priority
		c = ord(c)
		total += c-96 if c >= 97 else c-38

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


