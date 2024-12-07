from itertools import product

def f(n):
    return [x for x in product('+*|', repeat=n)]

for n in range(5):
    print('='*50)
    for p in f(n):
        print(p)
