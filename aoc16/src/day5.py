from hashlib import md5

def getNextHex(door, index):
	
	out = '9'*10
	while out[:5] != '0'*5:
		
		code = door + str(index)
		b = bytes(code, 'utf-8')
		out = md5(b).hexdigest()

		index += 1
	
	return out,index


def part1(data):
	door = data[0]
	password = ''

	index = 0
	while len(password) < 8:
		
		out, index = getNextHex(door, index)
		password += out[5]
		print(password, out)

	return password
	


def part2(data):
	door = data[0]
	password = ['_' for _ in range(8)]

	index = 0
	while '_' in password:
		
		out,index = getNextHex(door, index)
		pos, c = int(out[5], 16), out [6]

		if pos > len(password) : continue

		if password[pos] == '_':
			password[pos] = c
			print(''.join(password), door+str(index), out)
	

	return ''.join(password)

		


