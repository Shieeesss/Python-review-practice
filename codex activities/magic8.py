import random

num= random.randint(1,9)
question=input("Question:")

if num == 9:
    answer='Yes - definitely.'
elif num ==8 :
    answer=('It is decidedly so.')
elif num == 7:
    answer=('Without a doubt.')
elif num == 6:
    answer=('Reply hazy, try again.')
elif num == 5:
    answer=('Better not tell you now.')
elif num == 4:
    answer=('My sources say no.')
elif num == 3:
    answer=('Outlook not so good.')
elif num == 2:
    answer=('Very doubtful.')
else:
    answer=(" Ask again later")

print("Magic 8 Ball:"+ answer)