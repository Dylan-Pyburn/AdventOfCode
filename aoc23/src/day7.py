
memoize = {}

class Dir:
	def __init__(self, name, parent):
		self.name = name
		self.subdirs = {'..':parent}
		self.size = 0

	def getSize(self):
		'''Calculate the total size for each directory (including its subdirs)
		Store the sizes in memoize.'''
		total = 0
		
		# terminal case: leaf dir
		if len(self.subdirs) == 1:
			#memoize[self.name] = self.size
			return self.size

		# recursive case: has subdirs
		else:
			total = 0
			for name, d in self.subdirs.items():
				if not '..' in name:
					if name in memoize:
						total += memoize[name]
					else:
						size = d.getSize()
						memoize[d.name] = size
						total += size
		
			memoize[self.name] = total + self.size
			return total + self.size


def createFileSystem(data):
	topDir = Dir('~', None)
	currDir = topDir
	
	# create the file system
	for line in data[1:]:
		line = line.split()

		if line[0] == '$':
			cmd = line[1]
			if  cmd == 'cd':
				currDir = currDir.subdirs[line[2]]
			if cmd == 'ls':
				continue
		
		else:
			if line[0] == 'dir':
				currDir.subdirs[line[1]] = Dir(f'{currDir.name}/{line[1]}', currDir)
			else:
				currDir.size += int(line[0])

	topDir.getSize()
	return topDir


def part1(data):
	createFileSystem(data)

	# find the total
	total = 0
	for size in memoize.values():
		if size <= 100000:
			total += size

	return total


def part2(data):
	createFileSystem(data)

	unusedSpace = 70000000 - memoize['~']
	sizeNeeded = 30000000 - unusedSpace

	minSize = 99999999
	for size in memoize.values():
		if size > sizeNeeded:
			minSize = min(minSize, size)

	return minSize

