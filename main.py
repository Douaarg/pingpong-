from turtle import Turtle, Screen
from paddle import Paddle
from ball import Ball
import time

screen=Screen()
screen.setup(width=800, height=600)
screen.bgcolor('black')
screen.title("Octucode: Ping Pong")
screen.tracer(0)  # Turn off the screen updates for better performance
rpaddle=Paddle((350, 0))
lpaddle=Paddle((-350, 0))
ball=Ball()
screen.listen()
screen.onkey(rpaddle.go_up, "Up")
screen.onkey(rpaddle.go_down, "Down")
screen.onkey(lpaddle.go_up, "w")
screen.onkey(lpaddle.go_down, "s")
game_on=True
while game_on:
    screen.update()
    time.sleep(0.1)  # Control the speed of the game
    ball.goto(ball.xcor() + ball.x_move, ball.ycor() + ball.y_move)
    # Detect collision with the wall
    if ball.ycor() >= 280 or ball.ycor() <= -280:
        ball.y_move *= -1  # Reverse the y direction

    if (ball.xcor() >= 330) and ball.distance(rpaddle<=50)or (ball.xcor() <= -330) and (ball.distance(lpaddle)<=50):
        ball.x_move *= -1  # Reverse the x direction

   


screen.exitonclick()



