from collections import defaultdict

class Bot:

	def __init__(self, name):
		self.name		= name
		self.chips		= []
		self.high		= None
		self.low		= None

	def receive_chip(self, chip):
		if not chip in self.chips:
			self.chips.append(chip)
	
	def low_chip(self):
		return min(self.chips)

	def high_chip(self):
		return max(self.chips)

	
class Bin:
	
	def __init__(self, name):
		self.name		= name
		self.chips		= []

	def receive_chip(self, chip):
		if not chip in self.chips:
			self.chips.append(chip)

#================================================

bots = {}
bins = {}

def find(destName, destType='bot'):
	''' Find the correct bot or bin from 
		the bots or bins dictionaries.
		If the bot or bin doesn't exist,
		add it.
	'''
	# bin
	if destType == 'output':
		if not destName in bins:
			bins[destName] = Bin(destName)
		
		return bins[destName]

	# bot
	else:
		if not destName in bots:
			bots[destName] = Bot(destName)
		
		return bots[destName] 


def connect(name, lowType, lowName, highType, highName):
	parent			= find(name)
	parent.low		= find(lowName, lowType)
	parent.high		= find(highName, highType)
	

def pass_chips(bot):
	''' base cases:
			bot only has one chip, so no comparison
			next bot is a bin
		recursive case:
			next bot is a bot
	'''
	# bot only has one chip, no comparison
	if len(bot.chips) < 2:
		return
	
	#---- low -----
	bot.low.receive_chip(bot.low_chip())
	if bot.low is Bin:
		return	
	else:
		pass_chips(bot.low)

	#---- high ----
	bot.high.receive_chip(bot.high_chip())
	if bot.high is Bin:
		return
	else:
		pass_chips(bot.high)


def part1(data):
	valueRules, passRules = [], []

	# parse data into connection and value rules
	for line in data:
		line = line.split()
		if line[0] == 'value':
			valueRules.append(line)
		else:
			passRules.append(line)
	
	# build connections
	for rule in passRules:
		botName		= int(rule[1])
		lowType		= rule[5]
		lowDest		= int(rule[6])
		highType	= rule[10]
		highDest	= int(rule[11])
		
		connect(botName, lowType, lowDest, highType, highDest)

	# handle values recursively
	for rule in valueRules:
		botName		= int(rule[5])
		bot			= bots[botName]
		chip		= int(rule[1])
		
		bot.receive_chip(chip)
		pass_chips(bot)

	
	# finally, lets find the answer
	for name, bot in bots.items():
		if bot.low_chip() == 17 and bot.high_chip() == 61:
			return name

	return -1

def part2(data):
	out0 = bins[0].chips[0]
	out1 = bins[1].chips[0]
	out2 = bins[2].chips[0]

	return out0 * out1 * out2

