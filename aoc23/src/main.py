import sys
import time

def get_input(day):
	fname = f'src/input{day}'
	with open(fname, 'r') as infile:
		data = [line.rstrip() for line in infile.readlines()]
	return data


if __name__ == '__main__':
	try:
		startTime = time.time()

		args	= sys.argv[1:]
		day 	= int(args[0])
		data	= get_input(day)

		exec(f'from day{day} import part1, part2')
		
		print(f'Part 1: {part1(data)}') # type: ignore
		print(f'Part 2: {part2(data)}')	# type: ignore

		print('---- %5.4f seconds ---' % (time.time() - startTime))
	
	#except IndexError:
	#	print('run program with a day as arg')
	#except ValueError as ve:
	#	print(f'ValueError: day argument must be an int')
	except ImportError as ie:
		print(f'ImportError: {ie}')
	except FileNotFoundError as fnfe:
		print(f'FileNotFoundError: {fnfe}')
		
		
		




