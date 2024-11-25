from math import floor, log, log2

#------------------------------------------------
#	no math library

def nearest_power(num):
	power = 0
	while num > 1:
		num = num // 2
		power += 1
	return power

def solve1(num):

	power = nearest_power(num)
	nearest = 2 ** power
	diff = num - nearest

	return diff * 2 + 1 

#------------------------------------------------
#	using math

def solve1_math(n):
	return 2*n - 2**(1+floor(log2(n))) + 1

#------------------------------------------------
#	using bits

def solve1_bits(n):
	binstr = bin(n)
	binstr = binstr.lstrip('0b')
	binstr = binstr[1:] + binstr[0]
	return int(binstr,2)

#------------------------------------------------

def part1(data):
	num = int(data[0])

	print(solve1_bits(num))
	return solve1_math(num)

#================================================

def solve2(num):
		np = 3 ** floor(log(num-1,3))
		
		if num <= np*2:
			return num - np
		else:
			return num - np + num - 2 * np

#------------------------------------------------

def part2(data):
	num = int(data[0])

	return solve2(num)
	
