# turtle_practice.py
# ICT 8 Unit 5, Lesson 5.4: Movement with Turtle
# Follow the directions on the 5.4 web page. Type your code below each comment.

import turtle

# Example: Draw a Square (already written for you. Run the file first and watch.)
square_pen = turtle.Turtle()           # creates a turtle called square_pen that draws on the screen
for side in range(4):                  # repeats the two lines below 4 times, once for each side of the square
    square_pen.forward(100)            # moves square_pen 100 steps forward and draws a line
    square_pen.left(90)                # turns square_pen 90 degrees left, ready for the next side

# Practice 1: Draw a Triangle


# Practice 2: Draw a Rectangle


# Practice 3: Draw a Thick Blue Star


# Practice 4: Draw with the Arrow Keys


# Level Up: Colour Keys


# Keep this line at the very bottom of the file. Write it only once.
turtle.done()  # keeps the turtle window open so you can see your drawings
