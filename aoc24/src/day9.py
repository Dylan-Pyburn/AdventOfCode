from collections import defaultdict

def parse(data):
	data = data[0]
	blocks, spaces = [], []
	for i in range(len(data)):
		if i % 2 == 0:
			for j in range(int(data[i])):
				blocks.append(i//2)
		else:
			spaces.append(int(data[i]))
	
	return blocks, spaces


#====================================================================

def part1(data):
	blocks, spaces = parse(data)

	count = 0
	i = 0
	curr = blocks[0]
	while len(blocks) > 0:
		
		if blocks[0] == curr:
			count += i * blocks.pop(0)
			i += 1

		else:
			curr = blocks[0]
			for j in range(spaces.pop(0)):
				if len(blocks) > 0:	
					count += i * blocks.pop()
					i += 1

	return count

#--------------------------------------------------------------------

def parse2(data):
	data = data[0]

	disk, spaces = [], defaultdict(int)
	for i in range(len(data)):
		size = int(data[i])
		if i % 2 == 0:
			for j in range(size):
				disk.append(str(i//2))
		else:
			space_start = len(disk)
			for _ in range(size):
				disk.append('.')
				spaces[space_start] += 1

	return disk, spaces


def get_checksum(disk):
	total = 0
	for i, data in enumerate(disk):
		if data == '.':
			continue
		total += i * int(data)
	return total


def part2(data):
	disk, spaces = parse2(data)


	i = len(disk) - 1
	j = i - 1
	curr = disk[i]

	# attempt to move disk
	while i >= 0:
		# point j to the first pos to the left of curr block
		while disk[j] == curr:
			j -= 1

		# check if there is an open space for curr block
		start = len(disk)
		block_size = i-j
		for k, size in sorted(spaces.items()):
			if block_size <= size:
				start = k
				break

		# if there is open space, move the block
		if start <= j:
			# update spaces to shrink gap and update its start index
			spaces[k + block_size] = spaces[k] - block_size
			del spaces[k]

			# move each item 
			while i > j:
				disk[k] = disk[i]
				disk[i] = '.'
				i -= 1
				k += 1

		# point i to the next block we should try to move
		while i >= 1 and (disk[i] == '.' or int(disk[i]) >= int(curr)):
			i -= 1
		j = i - 1
		curr = disk[i]


	return get_checksum(disk)
