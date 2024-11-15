from itertools import combinations
from collections import deque
import copy
import re

class Item:
	
	def __init__(self, element):
		self.element = element

	def __repr__(self):
		return f'<{self.__class__.__name__}>: {self.element}'
	
	def __hash__(self):
		return hash(repr(self))

	def __eq__(self, other):
		return repr(self) == repr(other)


class Gen(Item):
	pass

class Chip(Item):
	pass

#------------------------------------------------

class Floor:
	
	def __init__(self, generators:set, chips:set):
		self.generators		= generators
		self.chips			= chips
	
	def __repr__(self):
		return f'<{self.__class__.__name__}>: {self.items}'

	@property
	def items(self) -> set[Item]:
		return self.generators.union(self.chips)
		
	def remove(self, item):
		if isinstance(item, Gen):
			self.generators.remove(item)
		else:
			self.chips.remove(item)

	def add(self, item):
		if isinstance(item, Gen):
			self.generators.add(item)
		else:
			self.chips.add(item)


class State:
	
	def __init__(self, elevator:int, floors:list[Floor], steps:int):
		self.elevator		= elevator
		self.floors			= floors
		self.steps			= steps
		self.top_floor		= len(floors)
		
	@property
	def bottom_floor(self) -> int:
		for i in range(len(self.floors)):
			if len(self.floors[i].items) > 0:
				return i

	def __repr__(self):
		res = f'[{self.steps}]: '
		for floor in self.floors:
			res += ','.join(floor.items) + '//'
		return res.rstrip('//')

	def __hash__(self):
		item_pairs = {}
		for i, floor in enumerate(self.floors):
			for chip in floor.chips:
				item_pairs[chip.element] = [i]
		for i, floor in enumerate(self.floors):
			for gen in floor.generators:
				item_pairs[gen.element].append(i)

		return hash(str(sorted(item_pairs.values())) + str(self.elevator))

	def __eq__(self, other):
		return hash(self) == hash(other)

	@property
	def is_complete(self):
		return all(len(f.items) == 0 for f in self.floors[:-1])

	@property
	def is_valid(self):
		for floor in self.floors:
			if floor.generators == set():
				continue
			for chip in floor.chips:
				if not any(chip.element == gen.element for gen in floor.generators):
					return False
		return True

	def next_states(self):
		curr_floor = self.floors[self.elevator]
		for dir in [-1, 1]:
			if self.elevator + dir < self.bottom_floor or self.elevator + dir >= self.top_floor:
				continue

			for num in [1,2]:
				for items in combinations(curr_floor.items, num):
					state = self.generate_state(dir, items)
					if state.is_valid:
						yield state

	def generate_state(self, dir, items):
		new_floors = copy.deepcopy(self.floors)
		for item in items:
			new_floors[self.elevator].remove(item)
			new_floors[self.elevator + dir].add(item)

		return State(elevator=self.elevator+dir, floors=new_floors, steps=self.steps+1)


#------------------------------------------------

def parse(data):
	re_chips			= re.compile(r'a (\w+)-compatible microchip')
	re_generators		= re.compile(r'a (\w+) generator')
	floors				= []

	for line in data:
		chips			= set(Chip(s) for s in re_chips.findall(line))
		generators		= set(Gen(g) for g in re_generators.findall(line))

		floors.append(Floor(generators=generators, chips=chips))
	
	return State(elevator=0, floors=floors, steps=0)


def solve(initial_state) -> int:
	queue = deque([initial_state])
	visited = set([initial_state])

	while queue:
		state = queue.popleft()
		if state.is_complete:
			return state.steps

		for next_state in state.next_states():
			if next_state not in visited:
				visited.add(next_state)
				queue.append(next_state)

	return 0


def part1(data):

	initial_state = parse(data)
	return solve(initial_state)


def part2(data):
	initial_state = parse(data)
	
	for element in ['elerium', 'dilithium']:
		initial_state.floors[0].add(Chip(element))
		initial_state.floors[0].add(Gen(element))
	
	return solve(initial_state)

