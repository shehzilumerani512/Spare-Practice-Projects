def table():
    a = int(input('input a number '))
    b = int(input('enter how many multiples do you want '))
    index = 1
    result = ''
    comma = ','
    while index != (b+1):
        result = result + comma + str(a * int(index))
        index = index + 1
    result = result.strip(',')
    print (result)
table()