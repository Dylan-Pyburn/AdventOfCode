''' solves the problem with an iterative solution '''
def part1(data):
	file	= data[0]
	newfile = '' 

	count = 0

	i = 0
	while i < len(file):
		
		# process marker
		if file[i] == '(':
			j = i+1
			while file[j] != ')':
				j += 1

			marker = file[i+1:j].split('x')
			size, times = int(marker[0]), int(marker[1])

			count += size * times
			
			i = j + size + 1

		# process normal character
		else:
			count += 1
			i += 1
	
	return count


''' Solves the problem with a recursive approach.
	This doesn't account for a parenteses that are
		not part of a marker.
'''
# recursive function to decompress all markers
# Return : total decompressed length
def decompress(target):

	# base : end of target
	if target == '':
		return 0
	
	# recursive : normal character
	elif target[0] != '(':
		return 1 + decompress(target[1:])

	# recursive : expand a marked section
	elif target[0] == '(':
		i				= target.index(')')
		marker			= target[1:i].split('x')
		size, times		= int(marker[0]), int(marker[1])

		marker_size		= decompress(target[i+1 : i+1+size])
		remaining_size	= decompress(target[i+1+size:])

		return times * marker_size + remaining_size


def part2(data):

	return decompress(data[0])
	


