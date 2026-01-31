#Guess The Number

# generate a random number 
# ask the user to make a guess 
# if not a valid number
#  print an error 

# if number < guess
#  print too high

# if number > guess
#  print too low

# else 
#  print well done 

import random

number = random.randint(1,100)

while True:
 
 guess = int(input("Enter the Number Between 1 to 100: "))

 if guess < number:
   print("Too low") 
 elif guess > number:
   print("Too high")
 else:
   print("congratulations You entered the correct answer")
   break
 


