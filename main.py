import turtle
import random

screen = turtle.Screen()
screen.title("Catch the Turtle")
screen.bgcolor("lightgreen")

score = 0
time_left = 20
game_over = False

score_display = turtle.Turtle()
score_display.hideturtle()
score_display.penup()
score_display.goto(0, 260)
score_display.write("Skor: 0", align="center", font=("Arial", 24, "normal"))

timer_display = turtle.Turtle()
timer_display.hideturtle()
timer_display.penup()
timer_display.goto(0, 220)

t = turtle.Turtle()
t.shape("turtle")
t.color("darkgreen")
t.shapesize(2, 2)
t.penup()

def catch(x, y):
    global score
    if not game_over:
        score += 1
        score_display.clear()
        score_display.write(f"Skor: {score}", align="center", font=("Arial", 24, "normal"))
        t.hideturtle()
        move_turtle()
        t.showturtle()

def move_turtle():
    x = random.randint(-250, 250)
    y = random.randint(-200, 200)
    t.goto(x, y)

def random_move():
    if not game_over:
        t.hideturtle()
        move_turtle()
        t.showturtle()
        screen.ontimer(random_move, 800)

def update_timer():
    global time_left, game_over
    if time_left > 0:
        timer_display.clear()
        timer_display.write(f"Süre: {time_left}", align="center", font=("Arial", 24, "normal"))
        time_left -= 1
        screen.ontimer(update_timer, 1000)
    else:
        game_over = True
        timer_display.clear()
        timer_display.write("Süre Bitti!", align="center", font=("Arial", 24, "normal"))
        t.hideturtle()

t.onclick(catch)

update_timer()
random_move()

turtle.mainloop()