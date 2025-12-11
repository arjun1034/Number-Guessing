import random

print("\nNumber Guessing Game\n")

print("Guess number 1 to 100")

num=random.randint(1, 100)
a=0
while True:
    g=int(input("\nEnter Your Number:"))
    a=a+1
    if g<num:
       print("Low ! try again")
    elif g>num:
       print("High ! try again")
    else:
        print("Congratulations...you guessed number is:",g)
        print("Attempts used:",a)
        break
    
