from collections import defaultdict
from math import sqrt, pow
import itertools


# put each point in its own circuit (set)
def parse(data):
    data = [line.split(',') for line in data]
    data = [(int(x), int(y), int(z)) for x,y,z in data]
    return data

#====================================================================

def getDistances(nodes):
    distances = []
    for i in range(len(nodes)-1):
        for j in range(i+1, len(nodes)):
            x1,y1,z1 = nodes[i]
            x2,y2,z2 = nodes[j]
            distance = (x1-x2)**2 + (y1-y2)**2 + (z1-z2)**2
            distances.append((distance, (i,j)))
    return distances

def findRoot(parents, i):
    #---- base: i is a root node
    if parents[i] == i:
        return i
    
    # recursive case: i has a parent:
    parents[i] = findRoot(parents, parents[i])
    return parents[i]

# find the parent of each item to know which circuit its in
def union(parents, i, j):
    # find i's circuit
    ci = findRoot(parents, i)

    # find j's circuit
    cj = findRoot(parents, j)

    # join the circuits by changing 
    # j's parent to i's parent
    parents[cj] = ci


def part1(data):
    nodes = parse(data)
    nodes = {i: node for i, node in enumerate(nodes)}

    # find all distances, in order 
    distances = getDistances(nodes)

    #---- union find algorithm
    
    # at the start, everything is its own parent
    parents = {i:i for i in range(len(nodes))}

    # connect points in order from shortest to longest distance,
    # skipping pairs that are in the same circuit (have the same parent)
    distances.sort()
    connections = 0
    for pair in range(1000):
        _, (i, j) = distances[pair]
        
        # skip items in the same circuit
        if findRoot(parents, i) == findRoot(parents, j):
            continue

        # union the circuits
        connections += 1
        union(parents, i, j)


    #---- find the total
    # keys: root nodes, values: how many nodes have that root
    sizes = defaultdict(int) 
    for i in (nodes.keys()):
        root = findRoot(parents, i)
        sizes[root] += 1
    
    ans = 1
    for s in sorted(sizes.values())[-3:]:
        ans *= s

    return ans

#--------------------------------------------------------------------

def part2(data):
    nodes = parse(data)
    nodes = {i: node for i, node in enumerate(nodes)}

    # find all distances, in order 
    distances = getDistances(nodes)

    #---- union find algorithm
    
    # at the start, everything is its own parent
    parents = {i:i for i in range(len(nodes))}

    # connect points in order from shortest to longest distance,
    # skipping pairs that are in the same circuit (have the same parent)
    distances.sort()
    connections = 0
    
    #for pair in range(len(distances)):
    #    _, (i, j) = distances[pair]

    for _, (i,j) in distances:
        # skip items in the same circuit
        if findRoot(parents, i) == findRoot(parents, j):
            continue

        # union the circuits
        connections += 1
        union(parents, i, j)
        
        if all(findRoot(parents,0) == findRoot(parents,k) for k in range(len(nodes))):
            break


    x1,_,_ = nodes[i]
    x2,_,_ = nodes[j]

    return x1 * x2


