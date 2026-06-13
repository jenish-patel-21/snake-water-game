import random

computer = random.choice([0,1,2])
youstr = input("Enter your choise S => SNAKE , W => WATER , G => GUN : ")
youstr_upper=youstr.upper()
choices = {
        'S' : 0,
        'W' : 1,
        'G' : 2
}

name = {
    0 : "SNAKE",
    1 : "WATER",
    2 : "GUN"

}

if youstr_upper not in choices:
    print("you choose wrong character : ")
else:
    you = choices[youstr_upper]
    print("you choose a : ",name[you],
          "\ncomputer chhose a : ",name[computer])
    
    if you == computer : 
        print("Its Draw ...")

    elif(you == 0 and computer == 1) or (you == 1 and computer == 2 ) or (you == 2 and computer==0):
        print("you win...")
    else:
        print("you loose")


    