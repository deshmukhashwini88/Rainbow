import turtle

# Create screen
screen = turtle.Screen()
screen.bgcolor("black")

# Create turtle
t = turtle.Turtle()
t.speed(0)
t.width(2)

# Rainbow colors
colors = ["red", "orange", "yellow", "green", "blue", "indigo", "violet"]

# Draw rainbow spiral
for i in range(200):
    t.pencolor(colors[i % 7])
    t.forward(i * 2)
    t.right(59)

turtle.done()