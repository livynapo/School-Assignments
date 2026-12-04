import turtle
window = turtle.Screen()
window.bgcolor("red")
t = turtle.Turtle()
t.color("dark blue")
t.pensize(2)
f = 1
for x in range(10, 500, 10):
    for y in range(2):
        t.forward(f+x)
        t.right(90)

window.mainloop()