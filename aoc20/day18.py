
with open('input18.txt') as file:
    data = file.readlines()
    data = [line.strip() for line in data]

def eval(num1,num2,op):
    if op == '+':
        return num1 + num2
    elif op == '*':
        return num1 * num2

def simplify(expr):
    while len(expr) > 1:
        num1 = int(expr.pop())
        op = expr.pop()
        num2 = int(expr.pop())
        result = eval(num1, num2, op)

        expr.append(str(result))

    return expr[0]

total = 0
for line in data:
    line = line.replace('(', '( ')
    line = line.replace(')', ' )')
    expression = line.split()

    stack = []
    
    for char in expression:
        
        if char.isdigit():
            stack.append(char)

        elif char in ['+','*']:
            stack.append(char)

        elif char == '(':
            stack.append(char)
        
        elif char == ')':
            order = []
            while stack[len(stack)-1] != '(':
                order.append(stack.pop())
            stack.pop()
            
            result = simplify(order)
            stack.append(result)

    if len(stack) > 0:
        stack.reverse()
        result = simplify(stack)
        stack = [result]
    
    total += int(stack[0])

print(total)

            
# part 2

def simplify_with_precedence(expr):
    while len(expr) > 1:
        done = False
        ordered, hold = [], []
        while not done and len(expr) > 0:
            ch = expr.pop()
            if ch == '+':
                done = True
            hold.append(ch)

        if len(expr) == 0 and not done:
            expr.append(simplify(hold))
        
        else:
            ordered.append(expr.pop())
            for _ in range(2):
                ordered.append(hold.pop())
            hold.append(simplify(ordered))

            while len(hold) > 0:
                expr.append(hold.pop())

    return expr[0]


total = 0
for line in data:
    line = line.replace('(', '( ')
    line = line.replace(')', ' )')
    expression = line.split()

    stack = []
    
    for char in expression:
        
        if char.isdigit():
            stack.append(char)

        elif char in ['+','*']:
            stack.append(char)

        elif char == '(':
            stack.append(char)
        
        elif char == ')':
            expr = []
            while stack[len(stack)-1] != '(':
                expr.append(stack.pop())
            stack.pop()

            result = simplify_with_precedence(expr)
            stack.append(result)

    if len(stack) > 0:
        stack.reverse()
        result = simplify_with_precedence(stack)
        stack = [result]
    
    total += int(stack[0])

print(total)
    
