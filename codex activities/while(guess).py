# Write code below 💖

guess = 0
tries = 0

while guess !=6 and tries < 4:
  guess = int(input('Guess the number: '))
  tries +=1

if guess != 6:
  print('Too Many attempt')
else:
  print ('You got it!')