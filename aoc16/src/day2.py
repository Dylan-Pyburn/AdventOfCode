
def part1(data):
    numpad = [
        [1,2,3],
        [4,5,6],
        [7,8,9]
    ]
    
    code = []
    row,col = 1,1

    for line in data:
        for D in line:
            match D:
                case 'U':
                    row = row-1 if row > 0 else row
                case 'D':
                    row = row+1 if row < 2 else row
                case 'L':
                    col = col-1 if col > 0 else col
                case 'R':
                    col = col+1 if col < 2 else col
                case _:
                    print('default')
                
        code.append(numpad[row][col])
    return ''.join([str(n) for n in code])
    

def part2(data):
	numpad = [
		['',  '','1', '', ''],
		['' ,'2','3','4', ''],
		['5','6','7','8','9'],
		['' ,'A','B','C', ''],
		['' ,'' ,'D', '', '']
	]

	code = []
	row,col = 2,0

	for line in data:
		for D in line:
			match D:
				case 'U':
					row = row-1 if row>0 and numpad[row-1][col] != '' else row
				case 'D':
					row = row+1 if row<4 and numpad[row+1][col] != '' else row
				case 'L':
					col = col-1 if col>0 and numpad[row][col-1] != '' else col
				case 'R':
					col = col+1 if col<4 and numpad[row][col+1] != '' else col
					
		code.append(numpad[row][col])
	return ''.join(code)
                        


