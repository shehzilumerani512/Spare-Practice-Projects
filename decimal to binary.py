# convert decimal to binary
def dectobin():
    dec = int(input('input a number '))
    bins = ''
    num = dec
    while num != 1:
        bins = bins + str(num % 2)
        num = round(num / 2)
    bins = '1' + bins    
    print (f'the binary form of decimal number {dec} is',bins)
dectobin()
    