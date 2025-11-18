gryffindor = 0
ravenclaw = 0
hufflepuff = 0
slytherin = 0
print('Q1) Do you like Dawn or Dusk?')
print('1) Dawn')
print('2) Dusk')
answer1 = int(input('Enter answer: '))

if answer1 == 1:
    gryffindor = +1
    ravenclaw = +1
elif answer1 == 2:
    hufflepuff = +1
    slytherin = +1
else:
    print("Wrong input.")

print(gryffindor, ravenclaw, hufflepuff, slytherin)

print('Q2) When I’m dead, I want people to remember me as:')
print('1) The Good')
print('2) The Great')
print('3) The Wise')
print('4) The Bold')

answer1 = int(input('Enter answer: '))

if answer1 == 1:
    hufflepuff = hufflepuff + 2
elif answer1 == 2:
    slytherin = slytherin + 2
elif answer1 == 3:
    ravenclaw = ravenclaw + 2
elif answer1 == 4:
    gryffindor = gryffindor + 2
else:
    print("Wrong input.")
print(gryffindor, ravenclaw, hufflepuff, slytherin)
print('Q3) Which kind of instrument most pleases your ear?')
print('1) The violin')
print('2) The trumpet')
print('3) The piano')
print('4) The drum')
answer1 = int(input('Enter answer: '))

if answer1 == 1:
    slytherin = slytherin + 4
elif answer1 == 2:
    hufflepuff = hufflepuff + 4
elif answer1 == 3:
    ravenclaw = ravenclaw + 4
elif answer1 == 4:
    gryffindor = gryffindor + 4
else:
    print("Wrong input.")

print(gryffindor, ravenclaw, hufflepuff, slytherin)




