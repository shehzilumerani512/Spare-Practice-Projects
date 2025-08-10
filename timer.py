import time
def time1():
    timeispos = False
    while timeispos == False:
        t = int(input('How many seconds do you want to set a timer for? '))
        if t > 0:
            timeispos = True
    timer(t)
    
def timer(t):
    i = 0
    for i in range(t):
        print(t - i)
        time.sleep(1)
    print(0)
    print ("BOOM time's over")

time1()