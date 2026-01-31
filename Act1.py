import turtle
turtle.Screen().bgcolor("lightblue")
turtle.Screen().setup(300,400)
kitty = turtle.Turtle()

num_sides = 6
l = 70
angle = 360.0 / num_sides

for i in range(num_sides):
    kitty.forward(l)
    kitty.right(angle)

turtle.done()
