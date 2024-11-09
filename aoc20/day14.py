
with open('input14.txt') as file:
    data = file.readlines()
    data = [ line.strip() for line in data]

def to_binary_str(x):
    reverseBits = []

    while x != 0:
        reverseBits.append(str(x%2))
        x = x // 2

    s = ''
    reverseBits.reverse()
    s = s.join(reverseBits)
    while len(s) < 36:
        s = '0' + s

    return s


def to_decmal_num(s):
    while s[0] != '1':
        s = s[1:]

    num = 0
    for i in range(len(s)):
        j = (len(s)-i-1)
        num += int(s[j]) * (2**i)

    return num

def config_mask(mask):
    config = {}
    for i in range(len(mask)):
        if mask[i] != 'X':
            config[i] = mask[i]

    return config

def get_mem_total():
    mem = {}
    mask = {}

    for line in data:
        line = line.split(' = ')
        
        if 'mask' in line[0]:
            mask = config_mask(line[1])

        else:
            memLoc = int(line[0][4:-1])
            num = int(line[1])
            binStr = to_binary_str(num)
            bits = list(binStr)
            
            for i,j in mask.items():
                bits[i] = j

            binStr = ''
            binStr = binStr.join(bits)
            mem[memLoc] = to_decmal_num(binStr)
            
    total = 0
    for i in mem.values():
        total += i

    return total

print(get_mem_total())


def get_addresses(s):
    if 'X' not in s:
        return s

    xi = s.index('X')
    s1 = s[:xi] + '1' + s[xi+1:]
    s0 = s[:xi] + '0' + s[xi+1:]
    
    addresses = ''
    addresses += get_addresses(s0) + ','
    addresses += get_addresses(s1)
    return addresses

def address_mask_total():
    mem = {}
    mask = ''

    for line in data:
        line = line.split(' = ')

        if 'mask' in line[0]:
            mask = line[1]

        else:
            num = int(line[1])

            loc = int(line[0][4:-1])
            bits = list(to_binary_str(loc))
            
            # apply mask
            for i in range(len(mask)):
                if mask[i] != '0':
                    bits[i] = mask[i]

            binLoc = ''
            binLoc = binLoc.join(bits)

            addresses = get_addresses(binLoc).split(',')

            for address in addresses:
                mem[address] = num

    total = 0
    for j in mem.values():
        total += j

    return total
           

print(address_mask_total())
