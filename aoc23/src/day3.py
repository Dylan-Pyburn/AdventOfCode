
def part1(data):
		
	total = 0	

	for r in range(len(data)):
		for c in range(len(data[r])):

			# continue if not at the beginning of a number
			if not data[r][c].isdigit() or c-1 >= 0 and data[r][c-1].isdigit():
				continue

			# check from the beginning of a number
			num = ""
			i = c

			# find the end of the number
			while i < len(data[r]) and data[r][i].isdigit():
				num += data[r][i]
				i += 1

			# check all around the num for symbols
			symbol = False
			for x in range(c-1, i+1):
				for y in range(r-1, r+2):
					if x >= 0 and x < len(data[r]) and y >= 0 and y < len(data):
						if not data[y][x].isdigit() and not data[y][x] == '.':
							symbol = True

			if symbol:
				total += int(num)

	return total



def part2(data):
	total = 0

	# items are (row, start index, end index)
	nums = []	# [ (row, col)] ] # [ (row, start col, end col+1) ]
	symbols = []	

	# find all numbers and *
	for r in range(len(data)):
		for c in range(len(data[r])):
			
			# check for *
			if data[r][c] == '*':
				symbols.append((r,c))
				continue

			# continue if not at the beginning of a number
			if not data[r][c].isdigit() or c-1 >= 0 and data[r][c-1].isdigit():
				continue

			# check from the beginning of a number
			num = ""
			i = c

			# find the end of the number
			while i < len(data[r]) and data[r][i].isdigit():
				num += data[r][i]
				i += 1
			
			nums.append((r,c,i))

	# check around all the *
	for r,c in symbols:
		n1,n2 = 0,0

		for y,x1,x2 in nums:
			num = int(data[y][x1:x2])

			if (r-1 <= y <= r+1) and ( x1-1 <= c <= x2):
				n2 = 0 if n1 == 0 else num
				n1 = num if n1 == 0 else n1
			
		total += n1 * n2
	
	return total

