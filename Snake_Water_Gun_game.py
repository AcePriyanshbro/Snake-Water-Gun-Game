import random

computer = ["Snake", "Water", "Gun"]

comp = random.choice(computer)

# print(comp)

choice = ["Snake", "Water", "Gun"]
user = input("Enter your choice :").capitalize()

if user in choice:
    print(f"You chose {user}")
    print(f"Computer chose {comp}")
    if(user==comp):
        print("Its A Draw!")
    elif(user=="Snake" and comp=="Water"):
        print("Congratulations! , You Won")
    elif(user=="Water" and comp=="Gun"):
        print("Congratulations! , You Won")
    elif(user=="Gun" and comp=="Snake"):
        print("Congratulations! , You Won")
    elif(user=="Snake" and comp=="Gun"):
        print("Oops! , You Lost, Try Again")
    elif(user=="Water" and comp=="Snake"):
        print("Oops! , You Lost, Try Again")
    elif(user=="Gun" and comp=="Water"):
        print("Oops! , You Lost, Try Again")
        
else:
    print("Invalid , Try Again!")
