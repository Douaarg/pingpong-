from turtle import Turtle, Screen
from paddle import Paddle
from ball import Ball

screen=Screen()
screen.setup(width=800, height=600)
screen.bgcolor('black')
screen.title("Octucode: Ping Pong")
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
    ball.goto(ball.xcor()+5,ball.ycor()+5)




