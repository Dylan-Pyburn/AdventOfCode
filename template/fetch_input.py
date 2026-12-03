import sys
import os
import requests

YEAR        = 'REPLACE WITH YEAR'
COOKIE_FILE = 'cookie.txt'
INPUT_DIR   = 'input'

def load_cookie() -> str:
    with open(COOKIE_FILE, 'r') as infile:
        cookie = infile.readline().rstrip()
    return cookie

def fetch_input(day:int, cookie:str) -> None:
    url     = f'https://adventofcode.com/{YEAR}/day/{day}/input'

    print(f'fetching input for day {day}')
    response = requests.get(url, headers={'Cookie':cookie})

    os.makedirs(INPUT_DIR, exist_ok=True)

    with open(f'{INPUT_DIR}/{day}.in', 'w') as outfile:
        text = response.text.rstrip()
        outfile.write(text)

if __name__ == '__main__':
    try:
        args    = sys.argv[1:]
        day     = int(args[0])
        cookie  = load_cookie()

        fetch_input(day, cookie)
    
    except IndexError:
        print('run program with a day as arg')
    except ValueError as ve:
        print(f'ValueError: day argument must be an int')


