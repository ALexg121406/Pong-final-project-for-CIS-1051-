import turtle

# SCREEN
wn = turtle.Screen()
wn.title("Pong Arcade Edition")
wn.bgcolor("black")
wn.setup(width=800, height=500)
wn.tracer(0)

# SCORE
score_a = 0
score_b = 0

# STATE
game_started = False
game_over = False

# PADDLES
paddle_a = turtle.Turtle()
paddle_a.speed(0)
paddle_a.shape("square")
paddle_a.color("white")
paddle_a.shapesize(stretch_wid=5, stretch_len=1)
paddle_a.penup()
paddle_a.goto(-350, 0)

paddle_b = turtle.Turtle()
paddle_b.speed(0)
paddle_b.shape("square")
paddle_b.color("white")
paddle_b.shapesize(stretch_wid=5, stretch_len=1)
paddle_b.penup()
paddle_b.goto(350, 0)

# BALL
ball = turtle.Turtle()
ball.speed(0)
ball.shape("circle")
ball.color("white")
ball.penup()
ball.goto(0, 0)
ball.dx = 3
ball.dy = 3

# TEXT
pen = turtle.Turtle()
pen.speed(0)
pen.color("white")
pen.penup()
pen.hideturtle()
pen.goto(0, 200)

menu = turtle.Turtle()
menu.speed(0)
menu.color("white")
menu.penup()
menu.hideturtle()
menu.goto(0, 0)

def paddle_a_up():
    y = paddle_a.ycor()
    paddle_a.sety(y + 20)

def paddle_a_down():
    y = paddle_a.ycor()
    paddle_a.sety(y - 20)

def paddle_b_up():
    y = paddle_b.ycor()
    paddle_b.sety(y + 20)

def paddle_b_down():
    y = paddle_b.ycor()
    paddle_b.sety(y - 20)

def start_game():
    global game_started
    game_started = True
    menu.clear()

def reset_game():
    global score_a, score_b, game_started, game_over
    score_a = 0
    score_b = 0
    game_started = True
    game_over = False
    ball.goto(0, 0)

wn.listen()
wn.onkeypress(paddle_a_up, "w")
wn.onkeypress(paddle_a_down, "s")
wn.onkeypress(paddle_b_up, "Up")
wn.onkeypress(paddle_b_down, "Down")
wn.onkeypress(start_game, "space")

menu.write("PONG GAME\nPRESS SPACE TO START", align="center", font=("Courier", 24, "normal"))

while True:
    wn.update()

    if not game_started:
        continue

    if game_over:
        menu.write("GAME OVER\nPRESS SPACE", align="center", font=("Courier", 24, "normal"))
        wn.onkeypress(reset_game, "space")
        continue

    ball.setx(ball.xcor() + ball.dx)
    ball.sety(ball.ycor() + ball.dy)

    if ball.ycor() > 240:
        ball.sety(240)
        ball.dy *= -1

    if ball.ycor() < -240:
        ball.sety(-240)
        ball.dy *= -1

    if ball.xcor() > 390:
        score_a += 1
        ball.goto(0, 0)
        ball.dx *= -1

    if ball.xcor() < -390:
        score_b += 1
        ball.goto(0, 0)
        ball.dx *= -1

    if (340 < ball.xcor() < 350 and paddle_b.ycor() - 50 < ball.ycor() < paddle_b.ycor() + 50):
        ball.setx(340)
        ball.dx *= -1

    if (-350 < ball.xcor() < -340 and paddle_a.ycor() - 50 < ball.ycor() < paddle_a.ycor() + 50):
        ball.setx(-340)
        ball.dx *= -1

    if score_a >= 5 or score_b >= 5:
        game_over = True

    pen.clear()
    pen.write(f"{score_a} : {score_b}", align="center", font=("Courier", 24, "normal"))
