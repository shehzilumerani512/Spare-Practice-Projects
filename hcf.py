#find hcf of 2 numbers

def hcf():
    x = int(input('enter a number '))
    y = int(input('enter another number '))
    hcf = 1
    if x < 0 or y < 0:
        print('error')
    if y < x:
        temp = y
        y = x
        x = temp
    index = 1
    while index <= x:
        if (x % index) == 0:
            if (y % index) == 0:
                hcf = index
        index = index + 1
    print(f'the highest common factor of {x} and {y} is',hcf)
hcf()