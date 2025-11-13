from turtle import *

def go_to_center():
    t1.penup()
    t1.goto(0,150)
    t1.pendown()

t1 = Turtle()
t1.speed(0)
t1.pensize(4)
t1.color('white')

scr = Screen()
scr.bgcolor("#222244")  # biru tua malam
t1.right(100)

go_to_center()
t1.circle(800,30)

go_to_center()

t1.pensize(2) #reset size pen

for i in range(20):
    if i % 2 == 0:
        t1.color('white')
        t1.fillcolor('yellow')
    else:
        t1.color('yellow')
        t1.fillcolor('white')

    t1.begin_fill()

    for j in range(2):
        t1.circle(120,90)
        t1.left(90)

    t1.end_fill()    
    t1.left(18)

go_to_center()
t1.setheading(0) #reset hadep kanan


hideturtle()
exitonclick()