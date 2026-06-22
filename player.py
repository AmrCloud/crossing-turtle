from turtle import Turtle
class Player(Turtle):
    def __init__(self):
        super().__init__()
        self.penup()
        self.goto(x=0,y=-280)
        self.shape("turtle")
        self.seth(90)

    def up(self):
        self.fd(10)

    def pos_reset(self):
        self.goto(x=0,y=-280)
