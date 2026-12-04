import turtle
window = turtle.Screen()
window.bgcolor("yellow")
tando = turtle.Turtle()
tando.color("blue")

tando.pensize(2)
for x in range(30):
    tando.right(15)
    for i in range(4):
     tando.forward(120)
     tando.right(90)


window.mainloop()
