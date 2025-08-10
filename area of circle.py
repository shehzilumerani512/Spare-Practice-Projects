#area of circle
def area():
    radius = float(input('enter radius of circle '))
    if radius > 0:
        area = 3.142 * radius * radius
        print (f'area of circle is', round(area,2))
    else:
        print('error')
area()
