import sys


def part1(data):
	max = 0
	curr = 0

	data.append('')
	for line in data:
		if line == '':
			if curr > max: max = curr
			curr = 0
		else:
			curr += int(line)

	return max



def part2(data):
	vals = []
	curr = 0
	
	
	for line in data:
		if line  == '':
			vals.append(curr)
			curr = 0
		else:
			curr += int(line)

	vals = sorted(vals)
	total = vals[-1] + vals[-2] + vals[-3]
	return 	total




#################################################
##	             MAIN                          ##
#################################################

def read_input(day):
	fname = f'src/input{day}'
	with open(fname, 'r') as file:
		data = file.readlines()
		data = [line.rstrip() for line in data]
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


