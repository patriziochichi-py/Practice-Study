#TODO 1: import the classes
#TODO 2: create screen and game title
#TODO 3: create the two player rackets
#TODO 4: create the ball in the middle
#TODO 5: create the middle line
#TODO 6: create the scores left and right
#TODO 7: create player and ball movement
#TODO 8: create collision with ball, players and walls
#TODO 9: the ball has to score points when touching the left and right walls
#TODO 10: the ball resets after a goal and restarts moving

from turtle import Screen
import random
from player import Player
from player2 import Player2
from scoreboard import Scoreboard
from ball import Ball
import time

screen = Screen()
screen.setup(width=800, height=600)
screen.bgcolor("black")
screen.title("Pong Game!")
screen.tracer(0)

right_paddle = Player()
left_paddle = Player2()

ball = Ball()
score = Scoreboard()

screen.listen()
screen.onkey(right_paddle.go_up, "Up")
screen.onkey(right_paddle.go_down, "Down")
screen.onkey(left_paddle.go_up, "w")
screen.onkey(left_paddle.go_down, "s")

game_is_on = True
while game_is_on:
    time.sleep(ball.move_speed)
    screen.update()
    ball.ball_move()

    #detect collision with the wall
    if ball.ycor() > 280 or ball.ycor() < -280:
        ball.bounce_y()

    #detect collision with right paddle
    if ball.distance(right_paddle) < 50 and ball.xcor() > 320 or ball.distance(left_paddle) < 50 and ball.xcor() < -320:
        ball.bounce_x()

    # right paddle misses
    if ball.xcor() > 380:
        ball.reset_ball()
        score.l_point()

    # left paddle misses
    if ball.xcor() < -380:
        ball.reset_ball()
        score.r_point()






















screen.exitonclick()