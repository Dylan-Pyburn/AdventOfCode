
class Range:
	
	def __init__(self, low:int, high:int):
		self.low	= low
		self.high	= high

	def __contains__(self, x):
		return self.low <= x <= self.high


	def overlaps(self, other):
		assert isinstance(other, Range)
		
		if self.low-1 <= other.low <= self.high+1:
			return True
		if self.low-1 <= other.high <= other.high+1:
			return True
		return False


	def expand(self, other):
		self.low = min(self.low, other.low)
		self.high = max(self.high, other.high)


def part1(data):
	
	# data = [(int(a), int(b)) for a,b in line.split('-') for line in data]

	lowest = 0

	ranges = []

	for high in data:
		new_r = Range(low, high)

		for r in ranges:
			if new_r.overlaps(r):
				r.expand(new_r)
		else:
			ranges.append(r)

	for i in range(3):
		if i == 1:
			break
	else:
		print('hi')



def part2(data):
	pass


