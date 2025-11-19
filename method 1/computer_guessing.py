import random
print("Guess one number from 1 to 100... I will try to guess it!..")
low =1
high=100
attempts=5
total_attempts=attempts

while attempts>0:
    if low>high:
        print("Your hints are confusing... range between invaild")
        break
    guess=random.randint(low,high)
    print(f"\n My guess is : {guess}")
    reply=input("Is your number is higher(H),lower(L), or correct(C) ?...").strip().upper()
    
    if reply.startswith("H"):
        low=guess+1
        attempts=attempts-1
        print(f"only {attempts} attempts left!..")
        
    elif reply.startswith("L"):
        high=guess-1
        attempts=attempts-1
        print(f"only {attempts} attempts left!..")
        
    elif reply.startswith("C"):
        used=total_attempts-attempts + 1
        print("Yay!.. I guessed it ")
        print(f"I guessed in {used} attempts...😍")
        break
    else:
        print("enter only h,l,or c..")
if attempts==0:
    print("\n I couldn't guess your number...😢")
   
    my_number = int(input("Can I know your number?... "))
    if guess > my_number:
        print(f"Your number is {guess - my_number} less than my guess.")
    else:
        print(f"Your number is {my_number - guess} more than my guess.")



