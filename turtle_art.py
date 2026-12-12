import turtle

screen = turtle.Screen()
screen.bgcolor("black")
screen.title("Seni Abstrak - Garis Memutar")
screen.setup(width=800, height=800)

# Setup turtle
t = turtle.Turtle()
t.speed(0)  
t.hideturtle()

colors = ["#FF007F", "#00F0FF", "#7000FF", "#FFD700", "#00FF66", "#FF4500"]

for i in range(300):
    t.pencolor(colors[i % len(colors)])

    t.width(i / 80 + 1)


    t.forward(i * 1.2)
    t.left(59)  

screen.exitonclick()