# turtle_practice.py
# ICT 8 Unit 5, Lesson 5.4: Movement with Turtle
#
# How this file works:
# - Each practice is written inside its own function (a def).
# - Follow the numbered steps in the comments. Type the code yourself.
# - Delete the "pass" line under each def when you add your code.
# - When you run the file, type a practice number and press Enter.

import turtle


# ---------- Practice 1: Triangle ----------
def triangle():
    turtle.clearscreen()  # clears the screen so only this drawing shows

    # Step 1: Create a turtle called tri_pen with turtle.Turtle().

    # Step 2: Move it to a new spot: tri_pen.penup(), then tri_pen.goto(-200, -100), then tri_pen.pendown()

    # Step 3: Write a for loop with range(3). Use the variable name side.

    # Step 4: Inside the loop, move tri_pen.forward(120), then turn tri_pen.left(120).

    # Step 5: At the very bottom of this function, write turtle.done().

    pass


# ---------- Practice 2: Rectangle ----------
def rectangle():
    turtle.clearscreen()  # clears the screen so only this drawing shows

    # Step 1: Create a turtle called rect_pen with turtle.Turtle().

    # Step 2: Move it to a new spot: rect_pen.penup(), then rect_pen.goto(50, -100), then rect_pen.pendown().

    # Step 3: Write a for loop with range(2). Use the variable name side.

    # Step 4: Inside the loop, move rect_pen.forward(100), turn rect_pen.left(90), move rect_pen.forward(50), then turn rect_pen.left(90).

    # Step 5: At the very bottom of this function, write turtle.done().

    pass


# ---------- Practice 3: Thick blue star ----------
def star():
    turtle.clearscreen()  # clears the screen so only this drawing shows

    # Step 1: Create a turtle called star_pen with turtle.Turtle().

    # Step 2: Set the colour with star_pen.color("blue").

    # Step 3: Set the line thickness with star_pen.pensize(5).

    # Step 4: Move it to a new spot: star_pen.penup(), then star_pen.goto(150, 0), then star_pen.pendown().

    # Step 5: Write a for loop with range(5). Use the variable name point.

    # Step 6: Inside the loop, move star_pen.forward(150), then turn star_pen.right(144).

    # Step 7: At the very bottom of this function, write turtle.done().

    pass


# ---------- Practice 4: Drawing with the arrow keys ----------
def arrow_keys():
    turtle.clearscreen()  # clears the screen so only this drawing shows

    # Step 1: Create a turtle called brush with turtle.Turtle(). Set its speed with brush.speed(0), and put the pen down with brush.pendown().

    # Step 2: Write a def called draw_up, indented inside arrow_keys. Inside it, use brush.setheading(90), then brush.forward(20).

    # Step 3: Write a def called draw_down. Use heading 270 and brush.forward(20).

    # Step 4: Write a def called draw_left (heading 180) and a def called draw_right (heading 0).

    # Step 5: Write a def called clear_drawing that runs brush.clear().

    # Step 6: Create the screen with screen = turtle.Screen(), then write screen.listen().

    # Step 7: Link each key to its def. For example: screen.onkey(draw_up, "Up"). Do the same for "Down", "Left", "Right", and "c" (for clear_drawing).

    # Step 8: At the very bottom of this function, write screen.mainloop(). Click the window, press the keys, and test them.

    # Level up (optional): Add a def called make_red that runs brush.color("red"), and a def called make_blue that runs brush.color("blue"). Link them with screen.onkey(make_red, "r") and screen.onkey(make_blue, "b"). Put these lines above screen.mainloop().

    pass


# ---------- Menu: choose a practice ----------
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
