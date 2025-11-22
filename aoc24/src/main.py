import os
import sys
import time
import requests

INPUT_DIR   = 'input'
COOKIE_FILE = "cookie.txt"
YEAR 		= 2024

#================================================
#		PUZZLE INPUT
#================================================

class InvalidCookieExpection(Exception):
    def __init__(self, error_code):
        self.error_code = error_code
    
    def __str__():
        return f'Status {self.error_code}: check the cookie'


def load_cookie():
    with open(COOKIE_FILE, 'r') as infile:
        cookie = infile.readline().rstrip()
    return cookie

def fetch_input(day:int):
    url 		= f"https://adventofcode.com/{YEAR}/day/{day}/input"
    cookie 		= load_cookie()
    
    print(f'fetching input for day {day}')
    response	= requests.get(url, headers = {'Cookie': cookie})
    
    if response.status_code != 200:
        raise InvalidCookieException(response.status_code)

    # write the file
    with open(f'input/{day}.in', 'w') as outfile:
        text = response.text.rstrip().split('\n')
        for line in text:
            outfile.write(line+'\n')


def load_input(day:int, fname:str=None) -> list:
	if not fname:
		fname = f'{INPUT_DIR}/{day}.in'

	if not os.path.exists(fname):
		fetch_input(day)

	with open(fname, 'r') as infile:
		data = [line.rstrip() for line in infile.readlines()]
	return data


if __name__ == '__main__':
	try:
		#---- init ------------------------------
		args	= sys.argv[1:]
		day 	= int(args[0])
		fname	= args[1] if len(args) > 1 else None
		data	= load_input(day, fname)

		#---- start -----------------------------
		time_start = time.time()
		exec(f'from day{day} import part1, part2')
		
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
		print(f'-------- [{time_total:07.4f}s] --------')
	


	#except IndexError:
	#	print('run program with a day as arg')
	#except ValueError as ve:
	#	print(f'ValueError: day argument must be an int')
	except InvalidCookieError as ie:
		 print(f'InvalidCookieError: {ie}')
	except ImportError as ie:
		print(f'ImportError: {ie}')
	except FileNotFoundError as fnfe:
		print(f'FileNotFoundError: {fnfe}')
		
		
		




