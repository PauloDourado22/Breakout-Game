from turtle import Screen, Turtle
from paddle import Paddle
from ball import Ball
from brick import Brick

# Create game window
screen = Screen()
screen.setup(width=800, height=600)
screen.title("Breakout Game")
screen.bgpic("../assets/space_background.gif")
screen.tracer(0)
screen.getcanvas().configure(relief="flat", bd=0)

paddle = Paddle()
ball = Ball()
colors = [
    "#16C47F",  
    "#FFD65A",  
    "#FF9D23",  
    "#F93827",  
    "#FF6500"   
]

# Bricks setup
start_x = -350
start_y = 200
brick_width = 60
brick_height = 20
gap = 10
rows = 5
cols = 10

# Center the brick wall
total_width = cols * brick_width + (cols - 1) * gap
start_x = -total_width / 2 + brick_width / 2
start_y = 200

bricks = []

for row in range(rows):
    for col in range(cols):
        x = start_x + col * (brick_width + gap) 
        y = start_y - row * (brick_height + gap)
        color = colors[(row + col) % len(colors)]
        new_brick = Brick((x, y), color)
        bricks.append(new_brick)

# Lives
lives = 5

# Scoreboard setup
scoreboard = Turtle()
scoreboard.hideturtle()
scoreboard.color("white")
scoreboard.penup()
scoreboard.goto(0, 260)
scoreboard.write("❤️" * lives, align="center", font=("Courier", 16, "normal"))

# Pause message setup
pause_message = Turtle()
pause_message.hideturtle()
pause_message.color("yellow")
pause_message.penup()
pause_message.goto(0, 0)

# Pause state
is_paused = False

# Pause function
def toggle_pause():
    global is_paused
    is_paused = not is_paused
    if is_paused:
        pause_message.write("Game Paused", align="center", font=("Courier", 32, "bold"))
    else:
        pause_message.clear()

# Keyboard bindings
screen.listen()
screen.onkey(paddle.move_left, "Left")
screen.onkey(paddle.move_right, "Right")
screen.onkey(toggle_pause, "space")

game_is_on = True

while game_is_on:
    screen.update()
    
    if is_paused:
        continue
    
    ball.move()

    if ball.ycor() > 280:
        ball.bounce_y()
    
    if ball.xcor() > 380 or ball.xcor() < -380:
        ball.bounce_x()
    
    # Paddle collision
    if ball.distance(paddle) < 80 and ball.ycor() < -230:
        ball.bounce_y()

    # Brick collision
    for brick in bricks:
        if brick.isvisible() and ball.distance(brick) < 35:
            brick.hideturtle()
            bricks.remove(brick)
            ball.bounce_y()
            break
    
    # Check win
    if len(bricks) == 0:
        game_is_on = False
        scoreboard.clear()
        scoreboard.goto(0, 0)
        scoreboard.write("You Win!", align="center", font=("Courier", 24, "bold"))
    
    # Bottom collision
    if ball.ycor() < -300:
        lives -= 1
        scoreboard.clear()
        scoreboard.write("❤️" * lives, align="center", font=("Courier", 16, "normal"))
        ball.goto(0, -200)
        ball.x_move = 6
        ball.y_move = 6
    
    # End game when no more lives
    if lives == 0:
        game_is_on = False
        print("Game Over")

screen.update()
screen.mainloop() 
screen.exitonclick()

