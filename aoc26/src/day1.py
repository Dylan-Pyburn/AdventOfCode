from contextlib import aclosing
from typing import DefaultDict

def parse(data):
    bins = DefaultDict(int)
    for bin in data:
        bins[bin] += 1
    return bins

def order_bins(bins, descending=True):
    return [bin for bin,_ in sorted(bins.items(), reverse=descending, key=lambda x : x[1])]

#====================================================================

def part1(data):
    bins = parse(data)

    ans = 1
    for x in order_bins(bins, True)[:3]:
        ans *= int(x)

    return ans

#====================================================================

def part2(data):
    bins = parse(data)

    ans = 1
    for x in order_bins(bins, False)[:3]:
        ans *= int(x)

    return ans

