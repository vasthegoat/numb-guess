import random
numb = random.randint(1,10)
print ("guess the number,between 1 and 10 chosen by the random module")
 
guesses = 5
attempts = 0
while attempts < guesses:
    
    guess = int(input("enter your number :"))
    attempts += 1

    if guess < numb:
        print ("meh, too low")

    elif guess > numb:
        print("too high, dumbass")

    else:
        if attempts == 1:
           print ("ouu shi boi you cold")

        elif attempts <= 3:
           print(f"{attempts} tries i mean its alright like")

        elif attempts <=5:
           print(f"boi yo bum ass took {attempts} tries to guess ts, im crine")

        break
else:
    print(f"game over bum, the number was {numb}")