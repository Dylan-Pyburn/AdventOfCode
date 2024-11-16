
class Register:

	def __init__(self, name:'str', value:int=0):
		self.name		= name
		self.value		= value

	def __repr__(self) -> str:
		return f'<Reg> [{self.name}] : [{self.value}]'

	def __setattr__(self, name, value):
		if name == 'value':
			if not type(value) is int:
				raise TypeError('<Reg>: value [{value}] must be an int')

		super().__setattr__(name, value)


	def set(self, value:int):
		self.value = value

	def inc(self):
		self.value += 1

	def dec(self):
		if self.value > 0:
			self.value -= 1

#================================================
#	Instructions

def init(**kwargs) -> list[Register]:
	registers = {}
	for name in ['a','b','c','d']:
		val = kwargs[name] if name in kwargs else 0
		registers[name] = Register(name, val)
	return registers

#================================================

def run(data, registers):
	instptr = 0
	while instptr < len(data):
		line		= data[instptr]
		instr		= line[0]

		if instr == 'cpy':
			src = registers[line[1]].value if line[1] in registers else int(line[1])
			registers[line[2]].set(src)

		elif instr == 'inc':
			registers[line[1]].inc()

		elif instr == 'dec':
			registers[line[1]].dec()
			
		elif instr == 'jnz':
			num = registers[line[1]].value if line[1] in registers else int(line[1])
			if num > 0:
				instptr += int(line[2])
				continue

		instptr += 1

#================================================

def part1(data):
	data			= [line.split() for line in data]
	registers		= init()
	run(data, registers)
	
	return registers['a'].value


def part2(data):
	data			= [line.split() for line in data]
	registers		= init(c=1)
	run(data, registers)
	
	return registers['a'].value


