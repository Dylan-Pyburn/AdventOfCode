
class Disk():
	
	def __init__(self, name:int, size:int, initial:int):
		self.name		= name
		self.size		= size
		self.curr		= initial

	def __repr__(self):
		return f'<Disk {self.name:>2d}> [{self.curr:>2d} / {self.size:>2d}]'

	def __str__(self):
		ret = ['X' if i == self.curr else '_' for i in range(self.size)]
		return f'[{self.name}] [' + '.'.join(ret) + ']'

	@property
	def next_slot(self):
		#return 0 if self.curr == 0 else self.size - self.curr 
		#return self.curr % self.size 
		return self.size-self.curr

	def rotate(self):
		self.curr = (self.curr + 1) % self.size

	def future(self, num_rotations):
		return (self.curr + num_rotations) % self.size


#================================================

def get_disks(data):
	disks = []
	for line in data:
		line		= line.split()
		name		= int(line[1][1:])
		size		= int(line[3])
		initial		= int(line[-1][:-1])

		disks.append(Disk(name, size, initial))
	return disks

def show_disks(disks, time):
	print('='*50)
	print(f'time = {time}')
	for disk in disks:
		print(disk)
	print('='*50)

#================================================

def solve(disks):
	time = 0

	while not all(disk.future(disk.name) == 0 for disk in disks):
		time += 1
		for disk in disks:
			disk.rotate()
	return time
		

def solve_v2(disks):
	time = 0
	while not all(disk.future(time+disk.name) == 0 for disk in disks):
		time += 1
	return time


#================================================

def part1(data):
	disks	= get_disks(data)
	time	= solve_v2(disks)

	return time


def part2(data):
	disks	= get_disks(data)
	disks.append(Disk(len(disks)+1, 11, 0))
	time	= solve_v2(disks)

	return time

