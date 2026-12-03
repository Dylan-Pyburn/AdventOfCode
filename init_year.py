import sys
import os
import shutil
from pathlib import Path

TEMPLATE_DIR = 'template'


if __name__ == '__main__':
    try:
        args = sys.argv[1:]
        if len(args) == 0:
            print('provide a year')
            sys.exit(1)
        if len(args) > 1:
            print(f"{len(args)} args provided, expected 1")
            sys.exit(1)

        year = int(args[0])
        if year < 2015 or year > 2050:
            raise ValueError

        yearDir = 'aoc' + str(year-2000)
        if os.path.isdir(yearDir):
            print(f"it looks like a director for {year} already exists ({yearDir})")
            sys.exit(1)

        # copy template to the new directory
        shutil.copytree(TEMPLATE_DIR, yearDir)

        # insert the year into fetch_input
        p = Path(f"{yearDir}/fetch_input.py")
        text = p.read_text()
        text = text.replace("'REPLACE WITH YEAR'", str(year))
        p.write_text(text)

        # finish
        print(f"{yearDir}/ created, don't forget to add your session cookie to cookie.txt")

    except ValueError as e:
        print('year must be an int, 2015 <= year <= 2050')
        sys.exit(1)

    except Exception as e:
        print(e)

