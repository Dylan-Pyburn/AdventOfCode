import re


def parse(data, regex):
	insts = []
	for line in data:
		insts += regex.findall(line)
	return insts


def mul(a,b):
	return a*b


def process(data):
	expr = re.compile(r'mul\([0-9]+\,[0-9]+\)')

	insts = parse(data, expr)
	total = 0 
	for inst in insts:
		total += eval(inst)

	return total


def process_conditional(data):
	expr = re.compile(r"do\(\)|don't\(\)|mul\([0-9]+\,[0-9]+\)")

	insts = parse(data, expr)
	total = 0
	enabled = True
	for inst in insts:
		if enabled and 'mul' in inst:
			total += eval(inst)
		elif inst == 'do()':
			enabled = True  
		elif inst == "don't()":
			enabled = False

	return total


def part1(data):
	
	return process(data)


def part2(data):
	
	return process_conditional(data)


