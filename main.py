from time import sleep, time
from turtle import Turtle,Screen
from cars import Car
from player import Player
from scoreboard import Scoreboard

game_on = True

screen = Screen()
screen.setup(height=600,width=600)
screen.tracer(0)
screen.listen()

player = Player()
scoreboard = Scoreboard()

screen.onkey(fun=player.up,key="Up")


car_speed = 5
new_cars = []

last_spawn_time = time()
spawn_interval = 1

while game_on:
    scoreboard.write_level()
    sleep(0.1)
    screen.update()
    current_time = time()
    if current_time - last_spawn_time > spawn_interval:
        new_car = Car(car_speed=car_speed)
        new_cars.append(new_car)
        last_spawn_time = current_time
    for car in new_cars:
        car.move_car()
        if abs(player.xcor() - car.xcor()) < 50 and abs(player.ycor() - car.ycor()) < 20:
            scoreboard.write_game_over()
            game_on = False
    if player.ycor() > 290:
        player.pos_reset()
        scoreboard.level += 1
        scoreboard.clear()
        car_speed += 5

screen.exitonclick()