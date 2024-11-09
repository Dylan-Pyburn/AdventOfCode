with open('input13.txt') as file:
    data = file.readlines()
    data = [ line.strip() for line in data ]
    data[1] = data[1].split(',')

def get_id_minutes():
    arrival = int(data[0])
    ids = data[1]

    lowestWait = 99999999999
    lowestId = -1
    for id in ids:
        if id == 'x':
            continue
        else:
            id = int(id)
        
        div = arrival // id
        dif = id * (div + 1) - arrival

        if dif < lowestWait:
            lowestWait = dif
            lowestId = id

    return lowestId * lowestWait

print(get_id_minutes())

def get_modular_inverse(a,n):
    # find some x st a*x % n == 1
    #a %= n

    for x in range(1,n):
        if (a*x) % n == 1:
            return x
    return 1
    
# bus k at index i leaves at time t
# t+i % k == 0
# t % k == -i
# t % k == k - i
# so -i ==( k - (i%k ) % k
def get_earliest_departure():
    ids = []
    fullProduct = 1
    for i in range(len(data[1])):
        item = data[1][i]
        if item != 'x':
            k = int(item)
            i %= k
            ids.append(((k-i)% k,k))
            fullProduct *= k

    total = 0
    for i,x in ids:
        partialProduct = fullProduct // x

        inverse = get_modular_inverse(partialProduct, x)
        assert (partialProduct * inverse) % x == 1

        xi = i * inverse * partialProduct
        total += xi

        #print( (partialProduct*inverse)%x )

    return total % fullProduct

    

print(get_earliest_departure())