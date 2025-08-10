#solving a quadratic equation

def eqsolve():
    a = float(input('enter the coefficient of x square '))
    b = float(input('enter the coefficient of x '))
    c = float(input('enter the constant '))
    discriminant = (b * b) - 4*(a*c)
    if discriminant > 0:    
        x1 = (-b + (pow(discriminant,1/2)))/(2 * a)
        x2 = (-b - (pow(discriminant,1/2)))/(2 * a)
        print(f'the solutions of the equation are', x1, x2)
    else:
        if discriminant == 0:
            x1 = pow(c,1/2)
            print (f'the solution of the equation is', x1)
        else:
            print ('no real solutions ')
eqsolve()