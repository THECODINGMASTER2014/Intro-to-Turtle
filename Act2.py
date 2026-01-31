import turtle
turtle.Screen().bgcolor("lightblue")
turtle.Screen().setup(300,400)
kitty = turtle.Turtle()

num_sides = 3
l = 70
angle = 360.0 / num_sides

for i in range(num_sides):
    kitty.forward(l)
    kitty.right(angle)


kitty.penup()
kitty.right(angle)
kitty.left(angle)
kitty.pendown()

for i in range(num_sides):
    kitty.right(angle)
    kitty.forward(l)

turtle.done()