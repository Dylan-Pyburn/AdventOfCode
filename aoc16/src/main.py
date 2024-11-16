import sys
import time

def get_input(day:int, fname:str=None) -> list:
	if not fname:
		fname = f'src/in{day}'
	with open(fname, 'r') as infile:
		data = [line.rstrip() for line in infile.readlines()]
	return data


if __name__ == '__main__':
	try:
		#---- init ------------------------------
		args	= sys.argv[1:]
		day 	= int(args[0])
		fname	= args[1] if len(args) > 1 else None
		data	= get_input(day, fname)

		#---- start -----------------------------
		time_start = time.time()
		exec(f'from day{day} import part1, part2')
		
		#---- solve 1 ---------------------------
		answer1 = part1(data)
		time1	= time.time()
		print(f'Part 1: {answer1}') # type: ignore

		#---- solve 2 ---------------------------
		answer2 = part2(data)
		time2	= time.time()
		print(f'Part 2: {answer2}')	# type: ignore

		#---- time ------------------------------
		time_part1	= time1 - time_start
		time_part2	= time2 - time1
		time_total	= time_part1 + time_part2
		print('---- %5.4f seconds [%5.4fs + %5.4fs]' %(time_total, time_part1, time_part2))
	


	#except IndexError:
	#	print('run program with a day as arg')
	#except ValueError as ve:
	#	print(f'ValueError: day argument must be an int')
	except ImportError as ie:
		print(f'ImportError: {ie}')
	except FileNotFoundError as fnfe:
		print(f'FileNotFoundError: {fnfe}')
		
		
		




