import sys

def get_input(day):
	fname = f'src/input{day}'
	with open(fname, 'r') as infile:
		data = [line.rstrip() for line in infile.readlines()]
	return data


if __name__ == '__main__':
	try:
		args	= sys.argv[1:]
		day 	= int(args[0])
		data	= get_input(day)

		code = f'from day{day} import part1, part2'
		exec(code)
		
		print(f'Part 1: {part1(data)}') # type: ignore
		print(f'Part 2: {part2(data)}')	# type: ignore

	except ImportError as ie:
		print(f'ImportError: {ie}')
	except FileNotFoundError as fnfe:
		print(f'FileNotFoundError: {fnfe}')
	except Exception as exc:
		print(exc)
		
		
		




