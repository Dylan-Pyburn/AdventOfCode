from functools import cache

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


def part1(data):
	stones = parse(data)

	return solve(stones, 25)

#--------------------------------------------------------------------

@cache
def solve2(stone, blinks):
	
	if blinks == 0:
		return 1


	elif stone == 0:
		return solve2(1, blinks-1)

	elif len(str(stone)) % 2 == 0:
		stone_str = str(stone)
		middle = len(stone_str) // 2
		return  solve2(int(stone_str[middle:]), blinks-1) + \
			    solve2(int(stone_str[:middle]), blinks-1)

	else:
		return solve2(stone*2024, blinks-1)


def part2(data):
	stones = parse(data)

	count = 0
	for stone in stones:
		count += solve2(stone, 75)

	return count


