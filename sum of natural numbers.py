def sums():
    x = int(input('enter any number '))
    y = int(input('enter another number '))
    i = 1
    if x > y:
        temp = y
        y = x
        x = temp
    else:
        if x == y:
            print(f'the sum of the numbers from {x} to {y} inclusive is',y)
    index = y - x - 1
    result = x + y
    if index == 0:
        print (f'the sum of the numbers from {x} to {y} inclusive is',result)
    else:
        if index == 1:
            result = result + (x+1)
            print (f'the sum of the numbers from {x} to {y} inclusive is',result)
        else:
            while i <= index:
                result = result + (x + i)
                i = i + 1
            print (f'the sum of the numbers from {x} to {y} inclusive is',result)
sums()