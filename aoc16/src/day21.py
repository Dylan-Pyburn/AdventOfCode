
def parse(data):
	return [ line.split() for line in data ]


def swap_position(pw, i, j):
	pw = list(pw)
	temp  = pw[i]
	pw[i] = pw[j]
	pw[j] = temp
	return  ''.join(pw)

def swap_letter(pw, a, b):
	i,j = pw.index(a), pw.index(b)
	return swap_position(pw, i, j)

def swap(pw, x, y):
	if x.isdigit() and y.isdigit():
		return swap_position(pw, int(x), int(y))
	else:
		return swap_letter(pw, x, y)

def move(pw, i, j):
	pw = list(pw)
	pw.insert(j, pw.pop(i))
	return ''.join(pw)

def rotate(pw, shift, d):
	shift = shift % len(pw)
	if d == 'left':
		sub = pw[:shift]
		pw  = pw[shift:] + sub
	else:
		sub = pw[-shift:]
		pw  = sub + pw[:-shift]
	return pw

def rotate_based(pw, a):
	i = pw.index(a)
	shift = 1 + i + (1 if i >=4 else 0)
	return rotate(pw, shift, 'right')

def reverse(pw, i, j):
	sub = list(pw[i:j+1])
	sub.reverse()
	return pw[:i] + ''.join(sub) + pw[j+1:]

#====================================================================

PW = 'abcdefgh'

def part1(data):
	data = parse(data)

	pw = PW
	for line in data:
		cmd = line[0]
		
		if cmd == 'swap':
			x,y = line[2], line[5]
			pw = swap(pw, x, y)

		elif cmd == 'rotate':
			if line[1] == 'based':
				pw = rotate_based(pw, line[6])
			else:
				pw = rotate(pw, int(line[2]), line[1])

		elif cmd == 'reverse':
			pw = reverse(pw, int(line[2]), int(line[4]))

		elif cmd == 'move':
			pw = move(pw, int(line[2]), int(line[5]))

		else:
			print(line)


	return pw

			

#--------------------------------------------------------------------

def part2(data):
	data = parse(data)
	data.reverse()
	

	pw = 'fbgdceah'
	for line in data:
		cmd = line[0]
		
		if cmd == 'swap':
			x,y = line[2], line[5]
			pw = swap(pw, x, y)

		elif cmd == 'rotate':
			if line[1] == 'based':
				c = line[6]
				a = pw
				while rotate_based(a, c) != pw:
					a = rotate(a, 1, 'left')
				pw = a
			else:
				d = 'right' if line[1] == 'left' else 'left'
				pw = rotate(pw, int(line[2]), d)

		elif cmd == 'reverse':
			pw = reverse(pw, int(line[2]), int(line[4]))

		elif cmd == 'move':
			pw = move(pw, int(line[5]), int(line[2]))

		else:
			print(line)

	return pw

