from collections import defaultdict

def part1(data):

	message = ''

	for col in range(len(data[0])):
		seen = defaultdict(int)

		for row in data:
			ch = row[col]
			seen[ch] += 1

		seen = dict(sorted(seen.items(), key=lambda x:x[1], reverse=True))
		message += list(seen.keys())[0]

	return message

def part2(data):

	message = ''

	for col in range(len(data[0])):
		seen = defaultdict(int)

		for row in data:
			ch = row[col]
			seen[ch] += 1

		seen = dict(sorted(seen.items(), key=lambda x:x[1]))
		message += list(seen.keys())[0]

	return message


