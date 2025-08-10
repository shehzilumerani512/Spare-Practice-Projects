print ('Answer as a number')
operation = input('Do you want to perform 1:addition 2:subtraction 3:multiplication or 4:division? ')
if int(operation) == 1:
    a = int(input('enter number 1 '))
    b = int(input('enter number 2 '))
    c = a + b
else:
    if int(operation) == 2:
        a = int(input('enter bigger number '))
        b = int(input('enter smaller number '))
        c = a - b
    else:
        if int(operation) == 3:
            a = int(input('enter a number '))
            b = int(input('enter a second number '))
            c = a * b
        else:
            if int(operation) == 4:
                a = int(input('enter the number you want to divide '))
                b = int(input('enter the number you want to divide with '))
                c = a / b
            else:
                c = 'error'
print(c)