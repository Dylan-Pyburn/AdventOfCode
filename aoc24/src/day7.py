
def parse(data):
	nums =[]
	eqns  = []
	for line in data:
		line = line.split(':')
		nums.append(int(line[0]))
		eqns.append(list(map(int, line[1].split())))
	return nums, eqns


def is_equation(num, eqn, p2=False):
	if len(eqn) == 1:
		return num == eqn[0]
	
	if eqn[0] >= num:
		return False

	a, b, c = eqn[0], eqn[1], eqn[2:]

	if is_equation(num, [a+b] + c, p2):
		return True
	
	if is_equation(num, [a*b] + c, p2):
		return True

	if p2 and is_equation(num, [int(str(a)+str(b))] + c, p2):
		return True

	return False

#====================================================================

def part1(data):
	nums, eqns = parse(data)
	count = 0

	for num, eqn in zip(nums, eqns):
		if is_equation(num, eqn):
			count += num
	
	return count
	
#--------------------------------------------------------------------

def part2(data):
	nums, eqns = parse(data)
	count = 0

	for num, eqn in zip(nums, eqns):
		if is_equation(num, eqn, True):
			count += num
	
	return count

