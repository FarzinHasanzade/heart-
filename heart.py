import turtle
import math

turtle.bgcolor("black")
turtle.speed(10)
turtle.color("red")
turtle.pensize(3)
turtle.hideturtle()

def heart(t):
    x = 16 * math.sin(t)**3
    y = (13 * math.cos(t)
         - 5 * math.cos(2*t)
         - 2 * math.cos(3*t)
         - math.cos(4*t))
    return x, y

for i in range(1, 16):
    turtle.penup()

    for j in range(201):
        t = 2 * math.pi * j / 200
        x, y = heart(t)
        turtle.goto(x*i, y*i)
        turtle.pendown()

turtle.done()
