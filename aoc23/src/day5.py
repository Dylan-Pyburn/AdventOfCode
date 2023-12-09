
def get_mappings(data):
	mappings = {}
	
	i = 0
	while i < len(data):
		source, dest = data[i].split()[0].split('-to-')
		i += 1

		ranges = {}
		while data[i] != '':
			d,s,r = [int(d) for d in data[i].split()]
			
			ranges[s] = (d,r)
			i += 1
		
		mappings[source] = [dest, ranges]
		i += 1

	return mappings


def get_lowest_seed(seeds, mappings):
	lowest = 999999999999999
	for seed in seeds:
		
		curr = 'seed'
		while curr != 'location':
			dest,ranges = mappings[curr]
			for s,dr in ranges.items():
				d,r = dr
				if seed < s:
					continue
				if s < seed < s+r:
					seed = d + (seed - s) 
					break
			
			curr = dest

		if seed < lowest:
			lowest = seed

	return lowest



def part1(data):
	# seeds
	seeds = [int(seed) for seed in data[0].split()[1:]]

	# find all the ranges for all the mappings
	mappings = get_mappings(data[2:])

	# find the seed with the lowest destination
	return get_lowest_seed(seeds, mappings)

		

def part2(data):
	# seeds
	seeds = [int(seed) for seed in data[0].split()[1:]]

	# find all the ranges for all the mappings
	mappings = get_mappings(data[2:])

	
	
	lowest_ranges = {}
	dest, ranges = mappings['humidity']
	
	for s in ranges.values():
		d,r  = mappings[s]['range']

		lowest_output = 9999999999
		



		




