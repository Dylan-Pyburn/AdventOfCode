from collections import defaultdict

def isReal(name, checksum):

	seen = defaultdict(int)
	for word in name:
		for c in word:
			seen[c] += 1

	# first, sort by keys to put them in alph order (in case of tie)
	seen = dict(sorted(seen.items()))
	# then, sort by value for frequency
	seen = dict(sorted(seen.items(), key=lambda item: -1*int(item[1])))
	# take the top 5 keys
	top5 = list(seen.keys())[:5]
	
	# compare the top 5 keys to the checksum
	for key in top5:
		if not key in checksum:
			return False
	
	return True


def part1(data):

	data = [line.split('-') for line in data]

	total = 0

	for line in data:
		code = line.pop(-1)[:-1].split('[')
		num, checksum = int(code[0]), code[1]
		
		if isReal(line, checksum):
			total += num
		
	return total


def part2(data):
	
	data = [line.split('-') for line in data]

	total = 0

	for line in data:
		code = line.pop(-1)[:-1].split('[')
		num, checksum = int(code[0]), code[1]
		if not isReal(line, checksum): continue	

		phrase = ''

		offset = num % 26
		for word in line:
			for c in word:
				c = ord(c)
				assert 97 <= c <= 122

				for _ in range(offset):
					c = 97 if c == 122 else c+1

				phrase += chr(c)
		
			phrase += ' '
	
		if 'north' in phrase:
			print(phrase, num)
			return num


