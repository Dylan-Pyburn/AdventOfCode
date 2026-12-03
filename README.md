# Python Advent of Code

## How to Run

### Setup

Switch to the year's directory.

```
cd aoc26
```

Create a Python venv, activate it, and install the ```requests``` module.

```
python3 -m venv venv
source venv/bin/activate
pip install requests
```

Add your Advent of Code session cookie to ```cookie.txt```. It can be found in the request headers for "GET /", using Dev Tools.
From the 'Cookie' header, copy the entire value for the session cookie (ex: "session=123456789") into ```cookie.txt``` as one line.

### Start a day

The following uses day 1 as an example, but the 1 can be replaced with any day number that has been released for the year you're working on.

Activate ```venv```

```
source venv/bin/activate
```

The ```init``` script will create a file for your solution at ```src/day<num>.py```, and download your puzzle input to ```input/<num>.in```

```
# soln -> src/day1.py
# input -> input/1.in
./init 1 
```

Write your solution. The solutions for part 1 and part 2 should be returned from the solution file's ```part1``` and ```part2``` functions, respectively. The return type doesn't matter.

```
vim src/day1.py
```

Run your solution

```
./run 1
```
