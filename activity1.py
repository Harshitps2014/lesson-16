import random
playing=True
number=str(random.randint(0,9))
print("i will generate a random number from 0 to 9.you have to guess the number 1 digit at  a time")
print("the game will end when you 1 hero")
while playing:
    guess=input("give me your best guess: ")
    if number==guess:
        print("you win the game")
        print("the number was",number)
        break
    else:
        print("your guess is not quite right try again")