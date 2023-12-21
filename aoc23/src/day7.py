
cards = {'2':'02', '3':'03', '4':'04', '5':'05',
	 '6':'06', '7':'07', '8':'08', '9':'09',
	 'T':'10', 'J':'11', 'Q':'12', 'K':'13',
	 'A':'14'
	}


def find_hand_type(freqs):
	
	# five of a kind
	if 5 in freqs.values():
		return '7'
	
	# four of a kind
	if 4 in freqs.values():
		return '6'

	# full house
	if 3 in freqs.values() and 2 in freqs.values():
		return '5'
	
	# three of a kind
	if 3 in freqs.values():
		return '4'

	# two pair
	count = 0
	for v in freqs.values():
		if v == 2:
			count += 1
	if count == 2:
		return '3'
	
	# one pair
	if count == 1:
		return '2'

	# high card
	return '1'


def assess(hand):

	result = ''

	freqs = {}
	for h in hand:
		if h in freqs:
			freqs[h] += 1
		else:
			freqs[h] = 1
	
	# find what type the hand is
	result += find_hand_type(freqs)

	# encode each card in the hand
	for h in hand:
		result += cards[h]

	return result 	
	


def part1(data):
	
	hands = {d.split()[0] : d.split()[1] for d in data }

	hands = dict(sorted(hands.items(), key = lambda x: assess(x[0])))

	total = 0

	enum = enumerate(hands.values())
	for i,n in enum:
		total += (i+1) * int(n)

	return total
	
		
#======================================================================
#
#======================================================================


cards2 = {'2':'02', '3':'03', '4':'04', '5':'05',
	 '6':'06', '7':'07', '8':'08', '9':'09',
	 'T':'10', 'Q':'12', 'K':'13', 'A':'14',
	 'J':'00',
	}

def find_hand_type2(freqs:dict):

	# apply any jokers to the highest freq card thats not a joker
	maxk,maxv = 'J',0
	for k,v in freqs.items():
		if v > maxv and k != 'J':
			maxk = k
			maxv = v
	
	# dont pop the hand if its all jokers!
	if len(freqs) > 1:
		freqs[maxk] += freqs.pop('J')


	# five of a kind
	if 5 in freqs.values():
		return '7'
	
	# four of a kind
	if 4 in freqs.values():
		return '6'

	# full house
	if 3 in freqs.values() and 2 in freqs.values():
		return '5'
	
	# three of a kind
	if 3 in freqs.values():
		return '4'

	# two pair
	count = 0
	for v in freqs.values():
		if v == 2:
			count += 1
	if count == 2:
		return '3'
	
	# one pair
	if count == 1:
		return '2'

	# high card
	return '1'


def assess2(hand):

	result = ''

	freqs = {'J':0}
	for h in hand:
		if h in freqs:
			freqs[h] += 1
		else:
			freqs[h] = 1
	
	# find what type the hand is
	result += find_hand_type2(freqs)

	# encode each card in the hand
	for h in hand:
		result += cards2[h]

	return result 	
	

def part2(data):
	
	hands = {d.split()[0] : d.split()[1] for d in data }

	hands = dict(sorted(hands.items(), key = lambda x: assess2(x[0])))

	total = 0

	for h,v in hands.items():
		print(assess2(h), h,v)

	enum = enumerate(hands.values())
	for i,n in enum:
		total += (i+1) * int(n)

	return total



