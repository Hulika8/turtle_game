import turtle
import random

turtle_screen = turtle.Screen()
turtle_screen.title("Catch the Turtle")
turtle_screen.bgcolor("pink")
FONT = ("Arial", 30, "bold")
score = 0
game_over = False

#turtle list
turtle_list = []

#score turtle
score_turtle = turtle.Turtle()

#countdown turtle
countdown_turtle = turtle.Turtle()

#make turtle properties
x_coordinates = [-20,-10,0,10,20]
y_coordinates = [20,10,0,-10]
GRID_SIZE = 10

def setup_score_turtle():
    score_turtle.hideturtle()
    score_turtle.color("darkblue")
    score_turtle.penup()

    top_height = turtle_screen.window_height()/2
    y = top_height * 0.9
    score_turtle.setposition(0,y)
    score_turtle.write(arg="Score: 0", move=False, align="center", font=FONT)

def update_score():
    score_turtle.clear()
    score_turtle.write(arg="Score: {}".format(score), move=False, align="center", font=FONT)

def increase_score():
    global score
    if game_over:
        return
    score += 1
    update_score()

def make_turtle(x,y):
    t = turtle.Turtle()

    def handle_click(x,y):
        increase_score()
        #print(x,y)

    t.onclick(handle_click)
    t.penup()
    t.shape("turtle")
    t.shapesize(2,2)
    t.color("dark green")
    t.goto(x * GRID_SIZE, y * GRID_SIZE)
    turtle_list.append(t)

def setup_turtle():
    for x in x_coordinates:
        for y in y_coordinates:
            make_turtle(x,y)

def hide_turtle():
    for t in turtle_list:
        t.hideturtle()

#recursive function
def show_turtles_randomly():
    if not game_over:
        hide_turtle()
        random.choice(turtle_list).showturtle()
        turtle_screen.ontimer(show_turtles_randomly, 500)

def countdown(time):
    global game_over
    countdown_turtle.hideturtle()
    countdown_turtle.penup()
    countdown_turtle.color("darkblue")

    top_height = turtle_screen.window_height() / 2
    y = top_height * 0.9
    countdown_turtle.setposition(0, y - 30)
    countdown_turtle.clear()

    if time > 0:
        countdown_turtle.clear()
        countdown_turtle.write(arg="Time: {}".format(time), move=False, align="center", font=FONT)
        turtle_screen.ontimer(lambda : countdown(time-1), 1000)
    else:
        game_over = True
        hide_turtle()
        for t in turtle_list:
            t.onclick(None)
        countdown_turtle.clear()
        countdown_turtle.write(arg="GAME OVER!", move=False, align="center", font=FONT)

# # SPACE tusuna basınca skor artsın
# turtle_screen.listen()
# turtle_screen.onkey(increase_score, "space")

def start_game_up():

    turtle.tracer(0)
    setup_score_turtle()
    setup_turtle()
    hide_turtle()
    show_turtles_randomly()
    countdown(10)
    turtle.tracer(1)

start_game_up()
turtle.mainloop()