from turtle import Turtle

GAME_FONT = ("Courier", 18, "bold")

class Scoreboard(Turtle):
    def __init__(self):
        super().__init__()
        self.hideturtle()
        self.up()
        self.level = 1

    def write_level(self):
        self.goto(x=-240,y=270)
        self.write(f"Level: {self.level}", False, align="center", font=GAME_FONT)
    def write_game_over(self):
        self.goto(x=0,y=0)
        self.write("Game Over", False, align="center", font=GAME_FONT)