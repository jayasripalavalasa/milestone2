import random
user_choice=int(input("Enter your choice:type 0 for rock,1 for paper,2 for scissor:"))
computer_choice=random.randint(0,2)
print("computer choice:",computer_choice)
if computer_choice==user_choice:
    print("Draw")
elif computer_choice==0 and user_choice==2:
    print("You Lose")
elif user_choice==0 and computer_choice==2:
    print("You win")
elif computer_choice>user_choice:
    print("You Lose")
elif user_choice>computer_choice:
    print("You Win")

