import sys

if len(sys.argv) > 2:
    print('Too many arguments')
elif len(sys.argv) < 2:
    print('Too less arguments')
else:
    print ('Hello, My name is ', sys.argv)
    