import random

choices = {
    1: "rock",
    2: "paper",
    3: "scissor",
    4: "lizard",
    5: "spock"
}


print("==========================================")
print("Rock Paper Scissors Lizard Spock")
print("==========================================\n")

print("1) rock")
print("2) paper")
print("3) scissor")
print("4) lizard")
print("5) spock\n")

answer = 0
answer = input("Pick a number : ")

while answer == "":
    answer = input("Pick a number : ")
    
answer = int(answer)
    
cpu = random.randint(1,5)
print(f'\nyou pick : {choices[answer]}')
print(f'cpu pick : {choices[cpu]}\n')


if cpu==answer:
    print("Tie")
elif answer==1: #rock
    if cpu==2 or cpu==5:
        print("You lose")
    elif cpu==3 or cpu==4:
        print("You Win")
elif answer==2: #paper
    if cpu==3 or cpu==4:
        print("You lose")
    elif cpu==1 or cpu==5:
        print("You Win")
elif answer==3: #scissor
    if cpu==1 or cpu==5:
        print("You lose")
    elif cpu==2 or cpu==4:
        print("You Win")
elif answer==4: #lizard
    if cpu==1 or cpu==3:
        print("You lose")
    elif cpu==2 or cpu==5:
        print("You Win")
elif answer==5: #spock
    if cpu==2 or cpu==4:
        print("You lose")
    elif cpu==1 or cpu==3:
        print("You Win")
