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
            (num1[0]) = '-'
        else:
            while i < 3:
                if (num2[0]) == (num1[i]):
                    a = 'Y'
                    (num1[i]) = '-'
                else:
                    a = 'R'
                i = i + 1
        if (num2[1]) == (num1[1]):
            b = 'G'
            (num1[1]) = '-'
        else:
            while i < 3:
                if (num2[1]) == (num1[i]):
                    b = 'Y'
                    (num1[i]) = '-'
                else:
                    b = 'R'
                i = i + 1
        if (num2[2]) == (num1[2]):
            c = 'G'
            (num1[2]) = '-'
        else:
            while i < 3:
                if (num2[2]) == (num1[i]):
                    c = 'Y'
                    (num1[i]) = '-'
                else:
                    c = 'R'
                i = i + 1
        abc = a + b + c
        print(abc)
        if abc == 'GGG':
            guess = True
            print ('Yay you guessed it')
game()