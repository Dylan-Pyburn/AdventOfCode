
def parse(data):
	return list(map(int, data[0].split()))

#====================================================================

def solve(stones, blinks):

	for _ in range(blinks):
		new_stones = []
		for stone in stones:
			stone_str = str(stone)
			
			if stone == 0:
				new_stones.append(1)
			
			elif len(stone_str) % 2 == 0:
				middle = len(stone_str) // 2
				new_stones.append(int(stone_str[:middle]))
				new_stones.append(int(stone_str[middle:]))
				
			else:
				new_stones.append(stone * 2024)

		stones = new_stones

	return len(stones)

MEM = {}
def solve2(stone, blinks):
	if (stone,blinks) in MEM:
		return MEM[(stone, blinks)]
	
	if blinks == 0:
		total =  1


	elif stone == 0:
		total = solve2(1, blinks-1)

	elif len(str(stone)) % 2 == 0:
		stone_str = str(stone)
		middle = len(stone_str) // 2
		total = solve2(int(stone_str[middle:]), blinks-1) + \
			    solve2(int(stone_str[:middle]), blinks-1)

	else:
		total = solve2(stone*2024, blinks-1)

	MEM[(stone, blinks)] = total
	return total


def part1(data):
	stones = parse(data)

	return sum(solve2(stone, 25) for stone in stones)
	return solve(stones, 25)

#--------------------------------------------------------------------

def part2(data):
	stones = parse(data)

	return sum(solve2(stone, 75) for stone in stones)


