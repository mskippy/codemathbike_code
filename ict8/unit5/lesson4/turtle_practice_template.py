# turtle_practice.py
# ICT 8 Unit 5, Lesson 5.4: Movement with Turtle
# Follow the steps on the 5.4 web page. Write each practice inside its own function.

import turtle


# Practice 1: Triangle
def triangle():
    pass


# Practice 2: Rectangle
def rectangle():
    pass


# Practice 3: Thick blue star
def star():
    pass


# Practice 4: Drawing with the arrow keys (and the Level Up colour keys)
def arrow_keys():
    pass


# Menu: type a practice number and press Enter
choice = input("Type a practice number (1, 2, 3 or 4) and press Enter: ")

if choice == "1":
    triangle()
elif choice == "2":
    rectangle()
elif choice == "3":
    star()
elif choice == "4":
    arrow_keys()
else:
    print("Please type 1, 2, 3 or 4.")
