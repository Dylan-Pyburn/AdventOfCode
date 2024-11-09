with open('input23.txt') as file:
    data = file.readlines()
    data = [ line.strip() for line in data ]
    data = [ int(num) for num in data[0] ]
    
cups = data.copy()
currCup = cups[0]
for i in range(100):
    x = cups.index(currCup)
    cup1 = cups.pop((x+1)%len(cups))

    x = cups.index(currCup)
    cup2 = cups.pop((x+1)%len(cups))
    
    x = cups.index(currCup)
    cup3 = cups.pop((x+1)%len(cups))

    if currCup == min(data):
        x = max(data)
    else:
        x = currCup-1
    
    while x in [cup1, cup2, cup3]:
        if x == min(data):
            x = max(data)
        else:
            x -= 1

    x = cups.index(x)
    if x == len(cups)-1:
        for c in [cup1, cup2, cup3]:
            cups.append(c)
    else:
        for c in [cup3, cup2, cup1]:
            cups.insert(x+1, c)

    x = cups.index(currCup)
    x = (x+1)%len(cups)
    currCup = cups[x]

final = ''
for num in cups:
    final += str(num)
x = final.index('1')
final = final[x+1:] + final[:x]
print(final)

# part 2
class Node:
    def __init__(self, val, prev=None, next=None):
        self.val = val
        self.next = next
        self.prev = prev

class CircularLinkedList:
    def __init__(self):
        self.nodes = {}

    def insert_left(self, val, prevNode=None):
        newNode = Node(val)
        
        if prevNode is None:
            newNode.prev = newNode
            newNode.next = newNode
        else:
            newNode.next = prevNode.next
            newNode.prev = prevNode
            newNode.next.prev = newNode
            newNode.prev.next = newNode

        self.nodes[val] = newNode
        return newNode

    def pop_right(self, leftNode):
        delNode = leftNode.next
        val = delNode.val

        leftNode.next = leftNode.next.next
        leftNode.next.prev = leftNode

        del delNode
        del self.nodes[val]
        return val

    def find(self, val):
        return self.nodes[val]

    def get_list(self, marker=1):
        nums = []
        marker = self.nodes[marker]
        nums.append(marker.val)

        curr = marker.next
        while curr.val != marker.val:
            nums.append(curr.val)
            curr = curr.next

        return nums

MAX = 1000000

cups = CircularLinkedList()
prevNode =None
for i in data:
    prevNode = cups.insert_left(i, prevNode)

for x in range(max(data)+1, MAX+1):
    prevNode = cups.insert_left(x, prevNode)

currCup = cups.find(data[0])
for i in range(10000000):
    if i% 1000 == 0:
        print(i)
    cup1 = cups.pop_right(currCup)
    cup2 = cups.pop_right(currCup)
    cup3 = cups.pop_right(currCup)

    if currCup.val == 1:
        x = MAX
    else:
        x = currCup.val - 1

    while x in [cup1, cup2, cup3]:
        if x == 1:
            x = MAX
        else:
            x -= 1

    destination = cups.find(x)
    for c in [cup3, cup2, cup1]:
        cups.insert_left(c, destination)

    del destination
    
    currCup = currCup.next
    
#print(cups.get_list(currCup.val))

cup1 = cups.find(1)
total = cup1.next.val * cup1.next.next.val
print(total)


