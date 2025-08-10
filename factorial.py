#find the factorial of a number
def fact():
    x = int(input('enter a number '))
    i = 1
    answer = x
    if x < 0:
        print ('error')
    else:
        if x == 0 or x == 1:
            print (f'the factorial of {x} is',1)
        else:
            while i < x:
                answer = answer * i
                i = i + 1
            print(f'the factorial of {x} is', answer)
fact()
