import sys
import time

SRC_DIR     = 'src'
INPUT_DIR   = 'input'

#================================================
#		PUZZLE INPUT
#================================================

def load_input(day:int, fname:str='') -> list:
	if not fname:
		fname = f'{INPUT_DIR}/{day}.in'

	with open(fname, 'r') as infile:
		data = [line.rstrip() for line in infile.readlines()]
	return data


if __name__ == '__main__':
    try:
        #---- init ------------------------------
        args	= sys.argv[1:]
        day 	= int(args[0])
        fname	= args[1] if len(args) > 1 else ''
        data	= load_input(day, fname)

        #---- start -----------------------------
        time_start = time.time()
        exec(f'from src.day{day} import part1, part2')

        #---- solve 1 ---------------------------
        answer1 = part1(data)
        time1	= time.time()
        diff1	= time1 - time_start
        print(f'[{diff1:07.4f}s] Part 1: {answer1}') # type: ignore

        #---- solve 2 ---------------------------
        answer2 = part2(data)
        time2 	= time.time()
        diff2	= time2 - time1
        print(f'[{diff2:07.4f}s] Part 2: {answer2}')	# type: ignore

        #---- time ------------------------------
        time_total	= diff1 + diff2
        print("----------------------------")
        print(f'[{time_total:07.4f}s]')
	
    except IndexError as e:
        print(e)
    except ImportError as e:
        print(e)
    except FileNotFoundError as e:
        print(e)
		

