"""
For this program, you will tell Tina the Turtle to draw a triangle.

You should look at the previous programs to see how to use the turtle commands.
Copy lines of code from those programs to this one to draw a triangle.
"""

# These lines are needed in most turtle programs
import turtle                           # Tell Python we want to work with the turtle
turtle.setup(600,600,0,0)               # Set the size of the window

tina = turtle.Turtle()                  # Create a turtle named tina

tina.pencolor('green')                   # Set the pen color to blue
tina.forward(150)                       # Move tina forward by the forward distance
tina.right(240)                          # Turn tina right a quarter turn

tina.pencolor('green')                    # Set the pen color to red
tina.forward(150)                       # Continue the last two steps three more times
tina.right(240)                          # to draw a square

tina.pencolor('green')                  # Set the pen color to green
tina.forward(150)
tina.right(240)
               

turtle.exitonclick()                    # Close the window when we click on it