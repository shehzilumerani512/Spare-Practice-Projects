import random

print('rock', 'paper', 'scissor', sep='\n')
options = ['rock', 'paper', 'scissor']

random.shuffle(options)
choice = options[0]
print('I choose', choice) 