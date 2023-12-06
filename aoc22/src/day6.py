
def part1(data):
	buf = data[0]
	last4 = [buf[i] for i in range(4)]
	
	for i in range(4, len(buf)):
		if len(set(last4)) == 4:
			break

		last4.append(buf[i])
		last4 = last4[1:]

	return i



def part2(data):
	buf = data[0]
	last4 = [buf[i] for i in range(14)]

	for i in range(14, len(buf)):
		if len(set(last4)) == 14:
			break

		last4.append(buf[i])
		last4 = last4[1:]

	return i



