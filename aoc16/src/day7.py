
def parse(addr):
	supernets = []
	hypernets = []

	while '[' in addr and ']' in addr:
		a,b  = addr.index('['), addr.index(']')

		if a > 0:
			supernets.append(addr[:a])
		hypernets.append(addr[a+1 : b])

		addr = addr[b+1:]
	
	if addr != '':
		supernets.append(addr)

	return supernets, hypernets
	

def hasAbba(addr):
	
	if len(addr) < 4 : return False


	i = 0
	while i+3 < len(addr):
		a,b,c,d = addr[i], addr[i+1], addr[i+2], addr[i+3]
		
		if (not a == b) and (a == d) and (b == c):
			return True

		i += 1

	return False
	

def part1(data):

	count = 0

	for addr in data:
		supernets, hypernets = parse(addr)

		if any(hasAbba(addr) for addr in hypernets):
			continue

		if any(hasAbba(addr) for addr in supernets):
			count += 1

	return count


def getABA(supernets):
	ABA = []

	for net in supernets:
		i = 0
		while i < len(net)-2:
			a,b,c = net[i], net[i+1], net[i+2]

			if (not a == b) and (a == c):
				aba = a+b+c
				if not aba in ABA:
					ABA.append(aba)

			i += 1
	
	return ABA


def getBAB(ABA):
	BAB = []

	for a,b,c in ABA:
		BAB.append(b+a+b)

	return BAB


def part2(data):
	
	count = 0

	for addr in data:
		supernets, hypernets = parse(addr)
		
		ABA = getABA(supernets)
		BAB = getBAB(ABA)

		for bab in BAB:
			if any(bab in net for net in hypernets):
				count += 1
				break

	
	return count


		


