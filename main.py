import random

top_of_range=int(input("enter an integeral value from 0 till which you wanna guess "))

random_number=random.randint(0,top_of_range)



guess=0
while True:
    
    user_guess=int(input("enter you guess"))
    guess+=1
    if (user_guess==random_number):
        print("correct guess")
        
        break
    elif(user_guess>random_number):
        print("guess is greater")
        
    else:
        print("guess is smaller")
        
print("total number of guesses you took are :",guess)