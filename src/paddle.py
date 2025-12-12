from turtle import Turtle

# Create paddle
class Paddle(Turtle):
    def __init__(self):
        super().__init__()
        self.shape("square")
        self.color("white")
        self.shapesize(stretch_wid=1, stretch_len=5)
        self.penup()
        self.goto(0, -250) # bottom center initial position
    
    def move_left(self):
        new_x = self.xcor() - 40
        if new_x < -350: # left edge
            new_x = -350
        self.goto(new_x, self.ycor())

    def move_right(self):
        new_x = self.xcor() + 40
        if new_x > 350: # right edge
            new_x = 350
        self.goto(new_x, self.ycor())

