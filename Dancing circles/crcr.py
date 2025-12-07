import turtle
import random
import time
pen=turtle.Turtle()
screen=turtle.Screen()
turtle.colormode(255)
pen.speed(100)
# for i in range(4):
#     pen.forward(70)
#     pen.right(90)
while True:
    pen.color(random.randint(0,255),random.randint(0,255),random.randint(0,255))
    pen.circle(random.randint(10,100))
    pen.up()
    pen.goto(random.randint(-350,350),random.randint(-350,350))
    pen.down()
    time.sleep(0.2)
    pen.clear()

turtle.done()