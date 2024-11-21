
def flip(state):
	return ''.join('1' if s == '0' else '0' for s in state)


def gen_disk(state, size):

	# generate data for the disk
	while len(state) < size:
		state += '0' + flip(state[::-1])
	return state[:size]


def gen_checksum(disk):
	# first find the checksum
	checksum = ''
	for i in range(0, len(disk), 2):
		a,b = disk[i], disk[i+1]
		checksum += '1' if a == b else '0'
	
	# if checksum is the right length return it.
	# else repeat
	if len(checksum) % 2 == 1:
		return checksum
	else:
		return gen_checksum(checksum)


def part1(data):

	disk		= gen_disk(data[0], 272)
	checksum	= gen_checksum(disk)

	return checksum


def part2(data):

	disk		= gen_disk(data[0], 35651584)
	checksum	= gen_checksum(disk)

	return checksum


