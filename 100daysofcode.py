# Pizza
print("Welcome to python pizza deliveries!")
size = input("What size pizza do you want? S, M, L: ")
pepperoni = input("Do you want pepperoni on your pizza? Y or N: ")
extra_cheese = input("Do you want extra cheese? Y or N :")

bill = 0
if size == "S":
    bill +=15
elif size == "M":
    bill +=20
elif size == "L" :
    bill +=25
else:
    print("You type the wrong inputs.")

if pepperoni == "Y":
    if size == "S":
        bill +=2
    else:
        bill +=3

if extra_cheese == "Y":
    bill+=1

print(f"You final bill is: ${bill}.")

# Rollercoaster
print ("Welcome to the rollercoaster!")
height = int(input("What is your height in cm?"))
bill = 0

if height >= 120:
    print("You can ride the rollercoaster!")
    age = int(input("What is your age?"))
    if age <12:
        bill =5
        print("Child tickets are $5.")
    elif age <=18:
        bill =7
        print("Youth tickets are $7.")
    elif age >= 45 and age <=55:
        print ("Everything is going to be to be ok. have a free ride on us!")
    else:
        bill =12
        print("Adult tickets are $12.")

    Wants_photo = input("Do you want a photo taken? Y or N. ")
    if Wants_photo == "Y":
        bill +=3
    print (f"You final bill is ${bill}")
else:
    print ("Sorry, you have to grow taller before you can ride")


# Treasure Island
print ("Welcome to Treasure Island.")
print ("Your mission is to find the treasure.")
choice1 =input ('You\'re at a crossroad, where do you want to go? '
                'Type "Left" or "right".').lower()
if choice1 == "left":
    choice2 = input('You\'ve you come to a lake.'
                    ' There is an island in the middle  of the of the lake.'
                    'Type "wait" to wait for a boat. '
                    ' Type "swin" to swi across.').lower()
    if choice2 == "wait":
        choice3 = input("You arrive at the is land unharmed."
                        " There is house with 3 doors."
                        " One red, one yellow, one blue."
                        " Which color do you choosen?").lower()
        # Continue in game
        if choice3 == "red":
            print("It's a room full of fire. Game over")
        elif choice3 == "yellow":
            print("You found the treasure. You win")
        elif choice3 == "blue":
            print("You enter a room of beasts. Game over")
        else:
            print("You chose a door that doesn't exist. Game over")
    else:
        print("You het attacked by an angry trout. Game over")
    # continue in game
else:
    print("You fell in to a hole. Game over.")




