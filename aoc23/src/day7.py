
memoize = {}

class Dir:
	def __init__(self, name, parent):
		self.name = name
		self.parent = parent
		self.subdirs = {'..':parent}
		self.files = {}
		self.size = 0

	def getSize(self):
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


topDir = None
def createFileSystem(data):
	global topDir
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
				currDir.files[line[1]] = int(line[0])
				currDir.size += int(line[0])


def part1(data):
	createFileSystem(data)

	# find the total
	total = 0
	topDir.getSize()
	for size in memoize.values():
		if size <= 100000:
			total += size

	return total


def part2(data):
	createFileSystem(data)
	topDir.getSize()

	unusedSpace = 70000000 - memoize['~']
	sizeNeeded = 30000000 - unusedSpace

	minSize = 99999999
	for size in memoize.values():
		if size > sizeNeeded:
			minSize = min(minSize, size)

	return minSize

