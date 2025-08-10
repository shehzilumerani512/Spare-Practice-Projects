def power():
    index = 1
    a = input('input a number ')
    b = input('input a power for the first number ')
    if int(b) == 0:
        print(1)
    else:
        if int(b) > 0:       
            result = 1
            while index != (int(b)+1):
                result = result * int(a)
                index = index + 1
            print (result)
        else:
            result = 1
            while index != (0-int(b)+1):
                result = result * int(a)
                index = index + 1
            print (f'1/', result, sep='')
power()