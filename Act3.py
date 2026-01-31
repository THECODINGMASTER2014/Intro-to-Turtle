import turtle
turtle.Screen().bgcolor("lightblue")
turtle.Screen().setup(400,400)
kitty = turtle.Turtle()

size = 0

while True :
    for i in range(5):
        kitty.fd(size + 1)
        kitty.left(120)
        size = size - 5
    size = size + 1