
TRAP_PATTERNS = ['^^.', '.^^', '^..', '..^']

#====================================================================

def solve(row, rows_left, show=False):
	if show: print(row)

	# base case
	if rows_left == 1:
		return row.count('.')

	# recursive case.
	curr_row = '.' + row + '.'
	new_row = '.'
	for i in range(1, len(curr_row)-1):
		window		= curr_row[i-1:i+2]
		new_row	   += '^' if window in TRAP_PATTERNS else '.'
		
	return row.count('.') + solve(new_row[1:len(new_row)], rows_left-1)

#====================================================================

def loop_solve(first_row, num_rows):
	count		= first_row.count('.')
	curr_row	= f'.{first_row}.'

	for i in range(1, num_rows):
		new_row = ''
		for i in range(1, len(curr_row)-1):
			window		= curr_row[i-1:i+2]
			new_row	   += '^' if window in TRAP_PATTERNS else '.'

		count += new_row.count('.')
		curr_row = f'.{new_row}.'

	return count

#====================================================================

def part1(data):
	first_row = data[0]

	return solve(first_row, 40)


def part2(data):
	first_row = data[0]

	return loop_solve(first_row, 400000)

