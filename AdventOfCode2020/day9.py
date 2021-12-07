
def get_data():
    with open('input9.txt') as file:
        data = file.readlines()
        data = [ int(line.strip()) for line in data ]
        return data
        
data = get_data()

def solution_1(size):
    
    for i in range(size, len(data)):
        preamble = data[i-size:i]
        num = data[i]
        found = False

        for j in range(len(preamble)-1):
            num1 = preamble[j]
            for k in range(j+1,len(preamble)):
                num2 = preamble[k]
                n = num1+num2
                if n == num:
                    found = True
                    break

            if found == True:
                break

        if found == True:
           continue

        return num     

num = solution_1(25)
print(num)

def solution_2():
    found = False
    nums = []
    num = solution_1(25)

    for i in range(len(data)-1):
        found = False
        nums = [data[i]]

        for j in range(i+1, len(data)):
            nums.append(data[j])

            if sum(nums) == num:
               found = True
               break

            elif sum(nums) > num:
                break

        if found:
            break


    return min(nums) + max(nums)
    
print(solution_2())