import turtle

# Create turtle
t = turtle.Turtle()
t.speed(3)
t.pensize(2)

# Screen setup
sc = turtle.Screen()
sc.bgcolor("lightyellow")
sc.title("Drawing Multiple Shapes")

# -------- Square --------
t.color("blue")
t.penup()
t.goto(-250, 100)
t.pendown()

for i in range(4):
    t.forward(80)
    t.right(90)

# -------- Triangle --------
t.color("green")
t.penup()
t.goto(-50, 100)
t.pendown()

for i in range(3):
    t.forward(80)
    t.right(120)

# -------- Rectangle --------
t.color("red")
t.penup()
t.goto(150, 100)
t.pendown()

for i in range(2):
    t.forward(120)
    t.right(90)
    t.forward(60)
    t.right(90)

# -------- Circle --------
t.color("purple")
t.penup()
t.goto(-150, -100)
t.pendown()

t.circle(50)

# -------- Star --------
t.color("orange")
t.penup()
t.goto(100, -120)
t.pendown()

for i in range(5):
    t.forward(100)
    t.right(144)

# Finish
t.hideturtle()
turtle.done()

