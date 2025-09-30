import random
print("This is the Number Guessing Game\n")
def guessNumber():
    difficulty = input("Choose you difficulty level : Easy, Medium, Hard \n")
    difficulty = difficulty.lower()
    if difficulty == "easy":
        maxCount = 10
    elif difficulty == "medium":
        maxCount = 7
    else:
        maxCount = 5
    number = random.randint(1,100)
    count = 0    
    while count<maxCount:
        guess = int(input("Enter your guess: "))
        
        count+=1
        if guess == number:
            print("You Won in",count,"th  try\n")
            break
        elif guess < number:
            print("The guess is too low\n\n")
        elif guess > number:
            print("The guess is too high\n\n")
    if count==maxCount:
        print("YOu Lose\n")
        print("The Number you tried to guess was",number,"\n")
choice = 'Y'        
while choice == 'Y' or choice == 'y':
    guessNumber()
    choice = input("Do You wanna continue (Y/N): ")
    
    