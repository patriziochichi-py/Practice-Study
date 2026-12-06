import time
from turtle import Screen, Turtle
from player import Player
from car_manager import CarManager
from scoreboard import Scoreboard

#This is the background screen
screen = Screen()
screen.setup(width=600, height=600)
screen.tracer(0)
screen.bgcolor("white")

#This is the level score
score = Scoreboard()

#This is the player and it's movements
giovanni_t = Player()
screen.listen()
screen.onkey(giovanni_t.move_up, "Up")

#This is the car object
car_manager = CarManager()

#This is the while loop keeping the game going
game_is_on = True
while game_is_on:
    time.sleep(0.1)
    screen.update()
    car_manager.create_car()
    car_manager.move_cars()

    #Detects the player arriving at the finish line
    if giovanni_t.ycor() == 280:
        giovanni_t.next_level()
        score.update_scoreboard()
        car_manager.level_up()

    #Detect collision with cars
    for car in car_manager.all_cars:
        if car.distance(giovanni_t) < 20:
            game_is_on = False
            score.game_over()








screen.exitonclick()