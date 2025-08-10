import sys
if len(sys.argv) < 2:
    print('Too few arguments')
for arg in sys.argv[0:-1]:
    print ('Hello my name is', arg)