def makerectangle():
    a = int(input('Enter width of rectangle '))
    b = int(input('Enter height of rectangle '))
    c = input('Enter the character you want to make the rectangle out of ')
    _ = 0
    for _ in range(b):
        print (makerow(a,c))
    
    
def makerow(width, char):
    result = ''
    i = 0
    while i < width:
        result = result + ' ' + char
        i = i + 1
    result = result.strip(' ')
    return result
    
makerectangle()