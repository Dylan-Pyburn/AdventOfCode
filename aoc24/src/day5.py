from collections import defaultdict

def parse(data):
	rules = defaultdict(list)
	updates = []

	rulesSection = True
	for line in data:
		if line == '':
			rulesSection = False
			
		elif rulesSection:
			a,b = list(map(int, line.split('|')))
			rules[a].append(b)

		else:
			updates.append(list(map(int, line.split(','))))
	
	return rules, updates


def find_broken(rules, update):

	for i in range(len(update)):
		for j in range(len(update[:i])):
			if update[j] in rules[update[i]]:
				return i, j
	return -1,-1


def is_valid_update(rules, update):
	
	if find_broken(rules, update) == (-1,-1):
		return True
	
	return False

#====================================================================

def part1(data):

	rules, updates = parse(data)
	total = 0

	for update in updates:
		if is_valid_update(rules, update):
			mid = len(update) // 2
			total += update[mid]

	return total
	
#--------------------------------------------------------------------

def part2(data):
	rules, updates = parse(data)
	total = 0

	for update in updates:
		a,b = find_broken(rules, update)
		if not (a,b) == (-1,-1):
			while not is_valid_update(rules, update):
				a,b = find_broken(rules, update)

				temp = update[a]
				update[a] = update[b]
				update[b] = temp

			mid = len(update) // 2
			total += update[mid]
		
	return total	


