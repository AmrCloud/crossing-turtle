from turtle import Turtle
from random import randint,choice
CAR_COLORS = ["red",
    "crimson",
    "firebrick",
    "tomato",
    "salmon",
    "darkorange",
    "orange",
    "gold",
    "goldenrod",
    "darkgoldenrod",
    "yellow",
    "khaki",
    "palegoldenrod",
    "lemonchiffon",
    "lawngreen",
    "lime",
    "limegreen",
    "seagreen",
    "forestgreen",
    "darkgreen",
]
class Car(Turtle):
    def __init__(self,car_speed):
        super().__init__()
        self.up()
        self.goto(x=randint(330,500),y=randint(-250,250))
        self.color(choice(CAR_COLORS))
        self.car_speed = car_speed
        self.shape("square")
        self.shapesize(stretch_wid=1,stretch_len=4)

    def move_car(self):
        self.bk(self.car_speed)
