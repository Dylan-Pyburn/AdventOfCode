import sys


def part1(data):
	pass



def part2(data):
	pass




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


