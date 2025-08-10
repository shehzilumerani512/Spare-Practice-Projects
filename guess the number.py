def guess(a,b):
    import random
    code = random.randint(a,b)
    return code


def game():
    a = int(input('Enter minimum number '))
    b = int(input('Enter maximum number '))
    guesses = False
    if a > b:
        temp = a
        a = b
        b = temp
    import math
    tries = round(math.log(b-a))
    print (f'you have {tries} tries')
    count = 0
    code = guess(a,b)
    while guesses == False or count > tries:
        num = int(input('Guess the number '))
        if num == code:
            guesses = True
            print ('Yay you guessed it')
        else:
            if num < code:
                print('Your number is smaller, try entering a larger number')
            else:
                print ('Your number is bigger, try entering a smaller number')
            count = count + 1
            left = tries - count
            print (f'you have {left} tries left')
        if left == 0:
            print (f'You failed, the number was {code}')

game()