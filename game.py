def game():
    a = ''
    b = ''
    c = ''
    import random
    i = 0
    num1 = str(random.randint(1,999))
    guess = False
    while guess == False:
        num2 = input('Guess the 3 digit number ')
        num3 = num2
        if (num2[0]) == (num1[0]):
            a = 'G'
        else:
            while i < 3:
                if (num2[0]) == (num1[i]):
                    a = 'Y'
                else:
                    a = 'R'
                i = i + 1
        i = 0
        if (num2[1]) == (num1[1]):
            b = 'G'
        else:
            while i < 3:
                if (num2[1]) == (num1[i]):
                    b = 'Y'
                else:
                    b = 'R'
                i = i + 1
        i = 0
        if (num2[2]) == (num1[2]):
            c = 'G'
        else:
            while i < 3:
                if (num2[2]) == (num1[i]):
                    c = 'Y'
                else:
                    c = 'R'
                i = i + 1
        abc = a + b + c
        print (abc)
        if abc == 'GGG':
            guess = True
            print ('yay you did it', num2)
game()