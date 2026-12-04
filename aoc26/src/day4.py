
from re import I


def parse(data):
    pass

#====================================================================

def equal(a:str, b:str) -> bool:
    if len(a) != len(b):
        return False

    for i in range(len(a)):
        eq = (a[i] == b[i]) or (a[i] == '?') or (b[i] == '?')
        if not eq:
            return False

    return True

def starts_with(a:str, b:str) -> bool:
    '''Check if a starts with b'''
    if len(a) < len(b):
        return False

    return equal(a[:len(b)], b)

def get_blocks(line:str, di:int) -> list:
    i = 0
    blocks = []
    for _ in range((len(line) // di) + 1):
        blocks.append(line[i:i+di])
        i += di
    # trim any empty strings that get added to the end
    if not blocks[-1]:
        blocks = blocks[:-1]
            
    return blocks
    
def has_match(blocks:list) -> bool:
    # check that each block matches every other block
    for i in range(len(blocks) - 1):
        for j in range(i+1, len(blocks)):
            if not starts_with(blocks[i], blocks[j]):
                return False
    
    return True

def part1(data):
    count = 0

    for line in data:
        # start from blocks of one and move up
        # roygbvroy -> r o y g b v r o y -> ro yg bv ro y -> roy gbv roy -> etc
        for di in range(1, len(line)+1):
            blocks = get_blocks(line, di)
            
            if has_match(blocks):
                count += di
                break 
            
    return count

#====================================================================

def part2(data):
    line = ''.join(data)

    for di in range(1,len(line)):
        blocks = get_blocks(line, di)
        if has_match(blocks):
            return di
        
    return 0

