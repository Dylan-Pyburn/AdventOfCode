
def rect(screen, size):
	width, height = (int(x) for x in size.split('x'))
	
	for row in range(height):
		for col in range(width):
			screen[row][col] = '#'


def rotateRow(screen, instr):
	'''ex. instr: [y=A, by, B]'''
	row = int(instr[0][2:])
	pixels = screen[row]
	shift = int(instr[2]) % len(pixels)
	wrap = pixels[len(pixels) - shift : ]
	screen[row] = wrap + pixels[ : len(pixels) - shift ]
	

def rotateCol(screen, instr):
	'''ex instr: x=A by B'''
	col = int(instr[0][2:])
	pixels = [screen[row][col] for row in range(len(screen))]
	shift = int(instr[2]) % len(pixels)
	wrap = pixels[len(pixels) - shift : ]
	pixels = wrap + pixels[ : len(pixels) - shift ]

	for row in range(len(screen)):
		screen[row][col] = pixels[row]


def part1(data):
	screen = [ ['.' for _ in range(50)] for _ in range(6)]

	for instr in data:
		instr = instr.split()

		if instr[0] == 'rect':
			rect(screen, instr[1])
		elif instr[1] == 'row':
			rotateRow(screen, instr[2:])
		elif instr[1] == 'column':
			rotateCol(screen, instr[2:])

	for line in screen:
		print(''.join(line))

	return sum(line.count('#') for line in screen)



def part2(data):
	
	return 'The answer is on the screen ^'


