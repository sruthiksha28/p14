import turtle

screen = turtle.Screen()
screen.bgcolor("black")

pen = turtle.Turtle()
pen.pensize(5)

side_colours = ["red", "yellow", "green", "blue"]

for colour in side_colours:
    pen.color(colour)
    pen.forward(150)
    pen.right(90)

turtle.done()