from turtle import *

scr = Screen()
scr.bgcolor("black")  # biru tua malam

flowers = Turtle()
flowers.color('white')
flowers.speed(30)
flowers.width(2)

line_radius = 100

colors = [
    '#FF00FF',
    '#00FFFF',
    '#9933FF',
    '#FF3399',
    'white'
]
colors_index = 0

flowers.left(45) # miringin dikit

for flower in range(5):
    flowers.color(colors[colors_index])

    for daun in range(9): #banyak daun      [     #rumus ( 360/banyak daun = belokan per daun )      ]
        
        for line in range(2):
            flowers.circle(line_radius,90)    
            flowers.left(90)

        flowers.left(40)  #belokan per daun

    line_radius += 25
    colors_index += 1

    if colors_index >= len(colors):
        colors_index = 0

exitonclick()