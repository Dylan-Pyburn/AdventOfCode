from hashlib import md5

def get_triple(code):
	if len(code) < 3:
		return None
	elif code[0] == code[1] == code[2]:
		return code[0]
	else:
		return get_triple(code[1:])

def get_pentuple(code):
	if len(code) < 5:
		return None

	next5 = set(code[i] for i in range(5))
	if len(next5) == 1:
		return code[0]

	# recursive
	return get_pentuple(code[1:])

#================================================

def get_code(salt, index, extra_times):
	code		= salt + str(index)
	
	for i in range(extra_times+1):
		bcode		= bytes(code, 'utf-8')
		code		= md5(bcode).hexdigest()

	return code
	

def solve1(salt, extra_times=0, show=False):
	num_keys = 0
	check = {}

	index = 0
	while num_keys < 64:
		code	= get_code(salt, index, extra_times)
		triple	= get_triple(code)
		pent	= get_pentuple(code)

		if pent:
			if show: print(f'[{pent}] {code}')
			
			matches = []
			for i,c in check.items():
				if pent == c and index - i + 1< 1000:
					num_keys == 0
					matches.append(i)
			for match in matches:	
				num_keys += 1
				del check[match] 

				if show: print(f'  [{num_keys}] {match}')

				if num_keys >= 64:
					break
		
		if triple:
			check[index] = triple

		index += 1

	return match


def part1(data):
	salt 	= data[0]
	return	solve1(salt, show=False)

def part2(data):
	salt 	= data[0]
	return	solve1(salt, extra_times=2016)


