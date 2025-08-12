import turtle
import random
# Set up the screen with a white background
screen = turtle.Screen()
screen.bgcolor("white")
screen.setup(width=600, height=600)
# Create a turtle named 'pen' for drawing
pen = turtle.Turtle()
pen.speed(5)  # Set the fastest drawing speed
pen.pensize(2)  # Set pen size for drawing
pen.penup()  # Lift the pen to move without drawing
# Define grid parameters
rows = 5 # Number of rows
cols = 5  # Number of columns
size = 30  # Size of each "pixel"
colors = ["red", "green", "blue", "yellow", "orange", "purple", "pink", "brown", "gray", "black"]
# Calculate starting position to center the grid
start_x = -cols * size // 2
start_y = rows * size // 2
# Function to draw a single pixel (a filled square)
def draw_pixel(x, y, color="black"):
    pen.goto(x, y)  # Move to the specified position
    pen.pendown()
    pen.fillcolor(color)  # Set the fill color
    pen.begin_fill()
    for _ in range(4):
        pen.forward(size)
        pen.right(90)
    pen.end_fill()
    pen.penup()
# Loop through each row and column to draw the pixels
for row in range(rows):
    for col in range(cols):
        x = start_x + col * size
        y = start_y - row * size
        color = random.choice(colors)  # Randomly select a color
        draw_pixel(x, y, color)  # Draw the pixel at the specified position

# Hide the turtle after drawing
pen.hideturtle()
# Finish drawing and wait for user to click to exit
screen.exitonclick()
