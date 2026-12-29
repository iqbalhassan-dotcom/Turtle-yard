import turtle
import math
import random

# =========================================================
# SCREEN
# =========================================================
screen = turtle.Screen()
screen.setup(1000, 700)
screen.title("Turtle World")
screen.bgcolor("midnight blue")
screen.tracer(0)

t = turtle.Turtle()
t.speed(0)
t.hideturtle()

# =========================================================
# GROUND
# =========================================================
t.penup()
t.goto(-500, -340)
t.color("dark green")
t.begin_fill()
for i in range(2):
    t.forward(1000)
    t.left(90)
    t.forward(180)
    t.left(90)
t.end_fill()

# =========================================================
# GRASS
# =========================================================
grass = turtle.Turtle()
grass.speed(0)
grass.hideturtle()
grass.color("lime green")
grass.pensize(2)

for x in range(-480, 481, 35):
    grass.penup()
    grass.goto(x, -325)
    grass.setheading(75)
    grass.pendown()
    grass.forward(10)

    grass.penup()
    grass.goto(x + 8, -315)
    grass.setheading(105)
    grass.pendown()
    grass.forward(8)

grass.pensize(1)

# =========================================================
# PATH
# =========================================================
path = turtle.Turtle()
path.speed(0)
path.hideturtle()
path.color("sienna")
path.penup()
path.goto(-35, -150)
path.begin_fill()
path.goto(35, -150)
path.goto(75, -340)
path.goto(-75, -340)
path.goto(-35, -150)
path.end_fill()

# =========================================================
# HOUSE
# =========================================================
t.penup()
t.goto(-150, -150)
t.color("light gray")
t.begin_fill()

for i in range(2):
    t.forward(300)
    t.left(90)
    t.forward(200)
    t.left(90)

t.end_fill()

# =========================================================
# ROOF
# =========================================================
t.penup()
t.goto(-180, 50)
t.color("red")
t.begin_fill()
t.goto(0, 200)
t.goto(180, 50)
t.goto(-180, 50)
t.end_fill()

# =========================================================
# CHIMNEY
# =========================================================
t.penup()
t.goto(90, 100)
t.color("brown")
t.begin_fill()

for i in range(2):
    t.forward(35)
    t.left(90)
    t.forward(75)
    t.left(90)

t.end_fill()

t.penup()
t.goto(87, 175)
t.color("dark red")
t.begin_fill()

for i in range(2):
    t.forward(41)
    t.left(90)
    t.forward(10)
    t.left(90)

t.end_fill()

# =========================================================
# DOOR
# =========================================================
door = turtle.Turtle()
door.speed(0)
door.hideturtle()
door_open = False

def draw_door():
    door.clear()
    door.penup()
    door.goto(-35, -150)

    if door_open:
        door.color("saddlebrown")
        door.begin_fill()
        door.goto(5, -150)
        door.goto(5, -30)
        door.goto(-35, -30)
        door.goto(-35, -150)
        door.end_fill()
    else:
        door.color("brown")
        door.begin_fill()

        for i in range(2):
            door.forward(70)
            door.left(90)
            door.forward(120)
            door.left(90)

        door.end_fill()

        door.penup()
        door.goto(20, -90)
        door.dot(7, "yellow")

draw_door()

# =========================================================
# WINDOWS
# =========================================================
windows = turtle.Turtle()
windows.speed(0)
windows.hideturtle()

def draw_windows(light=False):
    windows.clear()

    glass = "yellow" if light else "gold"

    for x in [-120, 60]:

        windows.penup()
        windows.goto(x, -30)
        windows.color(glass)
        windows.begin_fill()

        for i in range(4):
            windows.forward(60)
            windows.left(90)

        windows.end_fill()

        windows.color("brown")
        windows.pensize(4)

        windows.penup()
        windows.goto(x + 30, -30)
        windows.setheading(90)
        windows.pendown()
        windows.forward(60)

        windows.penup()
        windows.goto(x, 0)
        windows.setheading(0)
        windows.pendown()
        windows.forward(60)

    windows.pensize(1)

# =========================================================
# TREES
# =========================================================
tree_layer = turtle.Turtle()
tree_layer.speed(0)
tree_layer.hideturtle()

leaf_sway = 0

def draw_tree(x, y, sway=0):

    # trunk
    tree_layer.penup()
    tree_layer.goto(x, y)
    tree_layer.setheading(0)
    tree_layer.color("brown")
    tree_layer.begin_fill()

    for i in range(2):
        tree_layer.forward(35)
        tree_layer.left(90)
        tree_layer.forward(100)
        tree_layer.left(90)

    tree_layer.end_fill()

    # main leaves
    tree_layer.penup()
    tree_layer.goto(x - 70 + sway, y + 55)
    tree_layer.color("forest green")
    tree_layer.begin_fill()
    tree_layer.circle(65)
    tree_layer.end_fill()

    tree_layer.penup()
    tree_layer.goto(x - 25 + sway, y + 65)
    tree_layer.color("forest green")
    tree_layer.begin_fill()
    tree_layer.circle(70)
    tree_layer.end_fill()

    tree_layer.penup()
    tree_layer.goto(x + 15 + sway, y + 55)
    tree_layer.color("forest green")
    tree_layer.begin_fill()
    tree_layer.circle(60)
    tree_layer.end_fill()

    # extra green leaves
    tree_layer.penup()
    tree_layer.goto(x - 80 + sway, y + 35)
    tree_layer.color("green")
    tree_layer.begin_fill()
    tree_layer.circle(48)
    tree_layer.end_fill()

    tree_layer.penup()
    tree_layer.goto(x - 35 + sway, y + 45)
    tree_layer.color("green")
    tree_layer.begin_fill()
    tree_layer.circle(55)
    tree_layer.end_fill()

    tree_layer.penup()
    tree_layer.goto(x + 15 + sway, y + 35)
    tree_layer.color("green")
    tree_layer.begin_fill()
    tree_layer.circle(48)
    tree_layer.end_fill()

    # top leaves
    tree_layer.penup()
    tree_layer.goto(x - 55 + sway, y + 115)
    tree_layer.color("green")
    tree_layer.begin_fill()
    tree_layer.circle(45)
    tree_layer.end_fill()

    tree_layer.penup()
    tree_layer.goto(x - 10 + sway, y + 125)
    tree_layer.color("forest green")
    tree_layer.begin_fill()
    tree_layer.circle(50)
    tree_layer.end_fill()

    tree_layer.penup()
    tree_layer.goto(x + 30 + sway, y + 105)
    tree_layer.color("green")
    tree_layer.begin_fill()
    tree_layer.circle(43)
    tree_layer.end_fill()

    small_leaves = [
        (-65, 75), (-45, 95), (-20, 70), (5, 90),
        (30, 75), (-50, 125), (10, 135), (45, 110)
    ]

    for dx, dy in small_leaves:
        tree_layer.penup()
        tree_layer.goto(x + dx + sway, y + dy)
        tree_layer.color("lime green")
        tree_layer.dot(18)

# =========================================================
# FLOWERS
# =========================================================
def draw_flower(x, y):

    t.penup()
    t.goto(x, y)
    t.setheading(90)
    t.color("green")
    t.pensize(4)
    t.pendown()
    t.forward(30)

    t.penup()
    t.goto(x, y + 30)
    t.dot(18, "pink")
    t.dot(7, "yellow")
    t.pensize(1)

draw_flower(-300, -310)
draw_flower(-250, -315)
draw_flower(250, -310)
draw_flower(300, -315)

# =========================================================
# CLOUD
# =========================================================
cloud = turtle.Turtle()
cloud.speed(0)
cloud.hideturtle()

cloud_x = -600
cloud_y = 100

def draw_cloud(x, y):

    cloud.clear()

    cloud.penup()
    cloud.goto(x, y)
    cloud.dot(45, "gray")

    cloud.goto(x + 30, y + 10)
    cloud.dot(55, "gray")

    cloud.goto(x + 65, y)
    cloud.dot(45, "gray")

    cloud.goto(x + 35, y - 10)
    cloud.dot(50, "gray")

# =========================================================
# BIRDS
# =========================================================
birds = turtle.Turtle()
birds.speed(0)
birds.hideturtle()
birds.color("black")
birds.pensize(3)

bird_x = -500
bird_y = 150

def draw_birds():

    birds.clear()

    birds.penup()
    birds.goto(bird_x, bird_y)
    birds.setheading(25)
    birds.pendown()
    birds.circle(12, 60)

    birds.penup()
    birds.goto(bird_x, bird_y)
    birds.setheading(155)
    birds.pendown()
    birds.circle(12, 60)

    birds.penup()
    birds.goto(bird_x + 80, bird_y + 40)
    birds.setheading(25)
    birds.pendown()
    birds.circle(10, 60)

    birds.penup()
    birds.goto(bird_x + 80, bird_y + 40)
    birds.setheading(155)
    birds.pendown()
    birds.circle(10, 60)

# =========================================================
# SUN / MOON
# =========================================================
sun = turtle.Turtle()
sun.speed(0)
sun.hideturtle()
sun.penup()

moon = turtle.Turtle()
moon.speed(0)
moon.hideturtle()
moon.penup()

# =========================================================
# STARS
# =========================================================
star_positions = [
    (-430, 250),
    (-350, 230),
    (-270, 270),
    (-180, 230),
    (-90, 280),
    (90, 260),
    (180, 230),
    (270, 270),
    (370, 240),
    (440, 290),
    (-400, 250),
    (-200, 260),
    (40, 250),
    (300, 240)
]

stars = []

for x, y in star_positions:

    star = turtle.Turtle()
    star.speed(0)
    star.hideturtle()
    star.penup()
    star.goto(x, y)
    stars.append(star)

# =========================================================
# SMOKE
# =========================================================
smoke = turtle.Turtle()
smoke.speed(0)
smoke.hideturtle()
smoke_timer = 0

# =========================================================
# RAIN
# =========================================================
rain = turtle.Turtle()
rain.speed(0)
rain.hideturtle()
rain.color("light blue")
rain.pensize(1)

rain_drops = []

for i in range(70):

    rain_drops.append([
        random.randint(-500, 500),
        random.randint(-50, 340)
    ])

# =========================================================
# LIGHTNING
# =========================================================
lightning = turtle.Turtle()
lightning.speed(0)
lightning.hideturtle()
lightning.color("white")
lightning.pensize(5)

lightning_timer = 0
lightning_active = False

# =========================================================
# BOYS
# =========================================================
boy1 = turtle.Turtle()
boy1.speed(0)
boy1.hideturtle()

boy2 = turtle.Turtle()
boy2.speed(0)
boy2.hideturtle()

boy1_x = -100
boy2_x = 150
boy_y = -180

boy1_moving = False
boy2_moving = False
run_frame = 0

def draw_boy(boy, x, y, shirt, running=False, phase=0):

    boy.clear()

    # head
    boy.penup()
    boy.goto(x, y + 100)
    boy.dot(45, "peachpuff")

    # hair
    boy.goto(x - 18, y + 120)
    boy.dot(28, "black")

    boy.goto(x, y + 125)
    boy.dot(30, "black")

    boy.goto(x + 18, y + 120)
    boy.dot(25, "black")

    # eyes
    boy.goto(x - 9, y + 103)
    boy.dot(4, "black")

    boy.goto(x + 9, y + 103)
    boy.dot(4, "black")

    # body
    boy.penup()
    boy.goto(x, y + 35)
    boy.setheading(90)
    boy.color(shirt)
    boy.pensize(24)
    boy.pendown()
    boy.forward(55)

    # arms
    boy.color("peachpuff")
    boy.pensize(10)

    if running and phase == 0:

        boy.penup()
        boy.goto(x - 12, y + 72)
        boy.setheading(155)
        boy.pendown()
        boy.forward(60)

        boy.penup()
        boy.goto(x + 12, y + 72)
        boy.setheading(25)
        boy.pendown()
        boy.forward(60)

    elif running and phase == 1:

        boy.penup()
        boy.goto(x - 12, y + 72)
        boy.setheading(205)
        boy.pendown()
        boy.forward(60)

        boy.penup()
        boy.goto(x + 12, y + 72)
        boy.setheading(335)
        boy.pendown()
        boy.forward(60)

    else:

        boy.penup()
        boy.goto(x - 12, y + 72)
        boy.setheading(215)
        boy.pendown()
        boy.forward(60)

        boy.penup()
        boy.goto(x + 12, y + 72)
        boy.setheading(325)
        boy.pendown()
        boy.forward(60)

    # legs
    boy.color("dark blue")
    boy.pensize(15)

    if running and phase == 0:

        boy.penup()
        boy.goto(x - 8, y + 35)
        boy.setheading(215)
        boy.pendown()
        boy.forward(78)

        boy.penup()
        boy.goto(x + 8, y + 35)
        boy.setheading(325)
        boy.pendown()
        boy.forward(78)

    elif running and phase == 1:

        boy.penup()
        boy.goto(x - 8, y + 35)
        boy.setheading(250)
        boy.pendown()
        boy.forward(78)

        boy.penup()
        boy.goto(x + 8, y + 35)
        boy.setheading(290)
        boy.pendown()
        boy.forward(78)

    else:

        boy.penup()
        boy.goto(x - 8, y + 35)
        boy.setheading(250)
        boy.pendown()
        boy.forward(72)

        boy.penup()
        boy.goto(x + 8, y + 35)
        boy.setheading(290)
        boy.pendown()
        boy.forward(72)

    # shoes
    boy.color("black")
    boy.pensize(10)

    boy.penup()
    boy.goto(x - 38, y - 30)
    boy.setheading(0)
    boy.pendown()
    boy.forward(20)

    boy.penup()
    boy.goto(x + 20, y - 30)
    boy.setheading(0)
    boy.pendown()
    boy.forward(20)

    boy.pensize(1)

# =========================================================
# FOOTBALL
# =========================================================
ball = turtle.Turtle()
ball.shape("circle")
ball.color("white")
ball.shapesize(0.8)
ball.penup()

progress = 0
direction = 1
arc_height = 180

# =========================================================
# GAME MODE
# =========================================================
game_mode = False

blue_score = 0
orange_score = 0

game_ball_x = 0
game_ball_y = -150

ball_velocity_x = 0
ball_velocity_y = 0

ball_in_game = False

# ORANGE DEFENDER AI
orange_ai_speed = 4
orange_defense_cooldown = 0

# =========================================================
# GOALS
# =========================================================
goal = turtle.Turtle()
goal.speed(0)
goal.hideturtle()

def draw_goals():

    goal.clear()

    if not game_mode:
        return

    goal.color("white")
    goal.pensize(5)

    # left goal
    goal.penup()
    goal.goto(-480, -170)
    goal.setheading(90)
    goal.pendown()
    goal.forward(70)

    goal.penup()
    goal.goto(-480, -170)
    goal.setheading(0)
    goal.pendown()
    goal.forward(35)

    goal.penup()
    goal.goto(-445, -170)
    goal.setheading(90)
    goal.pendown()
    goal.forward(70)

    # right goal
    goal.penup()
    goal.goto(480, -170)
    goal.setheading(90)
    goal.pendown()
    goal.forward(70)

    goal.penup()
    goal.goto(445, -170)
    goal.setheading(0)
    goal.pendown()
    goal.forward(35)

    goal.penup()
    goal.goto(445, -170)
    goal.setheading(90)
    goal.pendown()
    goal.forward(70)

    goal.pensize(1)

# =========================================================
# SCORE
# =========================================================
score_text = turtle.Turtle()
score_text.speed(0)
score_text.hideturtle()
score_text.color("white")

def draw_score():

    score_text.clear()

    if game_mode:

        score_text.penup()
        score_text.goto(0, 315)

        score_text.write(
            "GAME MODE     BLUE {}  -  {} ORANGE".format(
                blue_score,
                orange_score
            ),
            align="center",
            font=("Arial", 16, "bold")
        )

# =========================================================
# GOAL MESSAGE
# =========================================================
goal_message = turtle.Turtle()
goal_message.speed(0)
goal_message.hideturtle()
goal_message.color("yellow")

goal_message_timer = 0

def show_goal_message(message):

    global goal_message_timer

    goal_message.clear()
    goal_message.penup()
    goal_message.goto(0, 70)

    goal_message.write(
        message,
        align="center",
        font=("Arial", 24, "bold")
    )

    goal_message_timer = 75

# =========================================================
# RESET BALL
# =========================================================
def reset_game_ball():

    global ball_in_game
    global game_ball_x
    global game_ball_y
    global ball_velocity_x
    global ball_velocity_y

    ball_in_game = False

    game_ball_x = 0
    game_ball_y = -150

    ball_velocity_x = 0
    ball_velocity_y = 0

    ball.goto(game_ball_x, game_ball_y)

# =========================================================
# PLAYER CONTROLS
# =========================================================
def boy1_left():

    global boy1_x
    global boy1_moving

    if boy1_x > -400:

        boy1_x -= 15
        boy1_moving = True


def boy1_right():

    global boy1_x
    global boy1_moving

    if boy1_x < boy2_x - 60:

        boy1_x += 15
        boy1_moving = True


def boy2_left():

    global boy2_x
    global boy2_moving

    # Orange is AI controlled during Game Mode
    if game_mode:
        return

    if boy2_x > boy1_x + 60:

        boy2_x -= 15
        boy2_moving = True


def boy2_right():

    global boy2_x
    global boy2_moving

    # Orange is AI controlled during Game Mode
    if game_mode:
        return

    if boy2_x < 400:

        boy2_x += 15
        boy2_moving = True

# =========================================================
# TOGGLE GAME MODE
# =========================================================
def toggle_game():

    global game_mode
    global ball_in_game
    global game_ball_x
    global game_ball_y
    global ball_velocity_x
    global ball_velocity_y
    global game_paused

    game_mode = not game_mode

    if game_mode:

        game_paused = False
        reset_game_ball()
        draw_goals()
        draw_score()

    else:

        ball_in_game = False
        ball_velocity_x = 0
        ball_velocity_y = 0

        goal.clear()
        score_text.clear()
        goal_message.clear()

# =========================================================
# KICK BALL
# =========================================================
def kick_ball():

    global ball_in_game
    global ball_velocity_x
    global ball_velocity_y

    if game_mode and not game_paused and not ball_in_game:

        if game_ball_x <= 0:
            ball_velocity_x = 9
        else:
            ball_velocity_x = -9

        ball_velocity_y = 8
        ball_in_game = True

# =========================================================
# PAUSE
# =========================================================
game_paused = False

def toggle_pause():

    global game_paused

    if game_mode:

        game_paused = not game_paused

        if game_paused:

            score_text.clear()
            score_text.penup()
            score_text.goto(0, 70)

            score_text.write(
                "PAUSED - PRESS P TO CONTINUE",
                align="center",
                font=("Arial", 22, "bold")
            )

        else:

            draw_score()
            goal_message.clear()

# =========================================================
# RESET SCORE
# =========================================================
def reset_match():

    global blue_score
    global orange_score
    global game_paused

    if game_mode:

        blue_score = 0
        orange_score = 0
        game_paused = False

        goal_message.clear()
        reset_game_ball()
        draw_score()

# =========================================================
# DOOR
# =========================================================
def toggle_door():

    global door_open

    door_open = not door_open
    draw_door()

# =========================================================
# WEATHER
# =========================================================
weather_mode = 0

def change_weather():

    global weather_mode

    weather_mode += 1

    if weather_mode > 2:
        weather_mode = 0

# =========================================================
# CONTROLS
# =========================================================
screen.listen()

screen.onkeypress(boy1_left, "a")
screen.onkeypress(boy1_right, "d")

screen.onkeypress(boy2_left, "Left")
screen.onkeypress(boy2_right, "Right")

screen.onkeypress(toggle_game, "g")
screen.onkeypress(kick_ball, "space")
screen.onkeypress(toggle_pause, "p")
screen.onkeypress(reset_match, "r")
screen.onkeypress(toggle_door, "o")
screen.onkeypress(change_weather, "m")

# =========================================================
# DAY / NIGHT
# =========================================================
cycle = 0
cycle_speed = 0.002

# =========================================================
# ANIMATION
# =========================================================
def animate():

    global progress
    global direction
    global cloud_x
    global bird_x
    global smoke_timer
    global run_frame
    global boy1_moving
    global boy2_moving
    global cycle
    global lightning_timer
    global lightning_active
    global leaf_sway
    global ball_in_game
    global game_ball_x
    global game_ball_y
    global ball_velocity_x
    global ball_velocity_y
    global blue_score
    global orange_score
    global goal_message_timer
    global game_paused
    global orange_defense_cooldown

    # =====================================================
    # DAY / NIGHT
    # =====================================================
    cycle += cycle_speed

    if cycle > 1:
        cycle = 0

    brightness = (
        math.sin(cycle * 2 * math.pi) + 1
    ) / 2

    night_r = 15
    night_g = 20
    night_b = 55

    day_r = 100
    day_g = 190
    day_b = 235

    r = int(
        night_r +
        (day_r - night_r) *
        brightness
    )

    g = int(
        night_g +
        (day_g - night_g) *
        brightness
    )

    b = int(
        night_b +
        (day_b - night_b) *
        brightness
    )

    screen.bgcolor(
        "#{:02x}{:02x}{:02x}".format(r, g, b)
    )

    # =====================================================
    # SUN
    # =====================================================
    sun.clear()

    sun_angle = cycle * 2 * math.pi

    sun_x = 420 * math.cos(sun_angle)
    sun_y = -50 + 300 * math.sin(sun_angle)

    if sun_y > -100:

        sun.goto(sun_x, sun_y)
        sun.dot(85, "yellow")

    # =====================================================
    # MOON
    # =====================================================
    moon.clear()

    moon_angle = sun_angle + math.pi

    moon_x = 420 * math.cos(moon_angle)
    moon_y = -50 + 300 * math.sin(moon_angle)

    if moon_y > -100:

        moon.goto(moon_x, moon_y)
        moon.dot(75, "light yellow")

    # =====================================================
    # STARS
    # =====================================================
    for i, star in enumerate(stars):

        star.clear()

        if brightness < 0.35:

            star.goto(star_positions[i])

            value = (i + run_frame) % 4

            if value == 0:
                star.dot(4, "white")

            elif value == 1:
                star.dot(7, "white")

            else:
                star.dot(10, "white")

    # =====================================================
    # HOUSE LIGHTS
    # =====================================================
    if brightness < 0.45:
        draw_windows(True)
    else:
        draw_windows(False)

    # =====================================================
    # TREE ANIMATION
    # =====================================================
    leaf_sway = int(
        math.sin(run_frame * 0.5) * 4
    )

    tree_layer.clear()

    draw_tree(
        -420,
        -240,
        leaf_sway
    )

    draw_tree(
        380,
        -240,
        -leaf_sway
    )

    # =====================================================
    # CLOUD ANIMATION
    # =====================================================
    cloud_x += 1

    if cloud_x > 600:
        cloud_x = -650

    draw_cloud(
        cloud_x,
        cloud_y
    )

    # =====================================================
    # BIRD ANIMATION
    # =====================================================
    bird_x += 2

    if bird_x > 600:
        bird_x = -600

    draw_birds()

    # =====================================================
    # SMOKE ANIMATION
    # =====================================================
    smoke_timer += 1

    if smoke_timer >= 100:
        smoke_timer = 0

    smoke.clear()

    for i in range(4):

        x = 108 + (
            (smoke_timer + i * 18) % 35
        )

        y = 180 + i * 22

        smoke.penup()
        smoke.goto(x, y)

        smoke.dot(
            18 + i * 3,
            "gray"
        )

    # =====================================================
    # WEATHER
    # =====================================================
    rain.clear()

    if weather_mode == 1 or weather_mode == 2:

        for drop in rain_drops:

            drop[1] -= 8

            if drop[1] < -340:

                drop[1] = 340
                drop[0] = random.randint(
                    -500,
                    500
                )

            rain.penup()
            rain.goto(
                drop[0],
                drop[1]
            )

            rain.setheading(-70)
            rain.pendown()
            rain.forward(10)

    # =====================================================
    # LIGHTNING
    # =====================================================
    lightning_timer += 1
    lightning.clear()

    if lightning_timer > 300:
        lightning_timer = 0

    if weather_mode == 2:

        if (
            lightning_timer == 100
            or lightning_timer == 105
        ):
            lightning_active = True

    if lightning_active:

        lightning.penup()
        lightning.goto(260, 330)
        lightning.pendown()

        lightning.goto(245, 280)
        lightning.goto(265, 280)
        lightning.goto(235, 220)
        lightning.goto(255, 220)
        lightning.goto(220, 150)

        if lightning_timer > 110:

            lightning_active = False
            lightning.clear()

    # =====================================================
    # BOY ANIMATION
    # =====================================================
    run_frame += 1

    if run_frame >= 8:
        run_frame = 0

    phase = (
        0
        if run_frame < 4
        else 1
    )

    draw_boy(
        boy1,
        boy1_x,
        boy_y,
        "blue",
        boy1_moving,
        phase
    )

    draw_boy(
        boy2,
        boy2_x,
        boy_y,
        "orange",
        boy2_moving,
        phase
    )

    boy1_moving = False
    boy2_moving = False

    # =====================================================
    # GAME MODE
    # =====================================================
    if game_mode:

        draw_goals()

        if game_paused:

            score_text.clear()
            score_text.penup()
            score_text.goto(0, 70)

            score_text.write(
                "PAUSED - PRESS P TO CONTINUE",
                align="center",
                font=("Arial", 22, "bold")
            )

        else:

            draw_score()

            # goal message timer
            if goal_message_timer > 0:

                goal_message_timer -= 1

                if goal_message_timer == 0:
                    goal_message.clear()

            # =================================================
            # ORANGE DEFENDER AI
            # =================================================
            if ball_in_game:

                # Orange follows the ball,
                # but stays on his defensive side.
                target_x = max(
                    120,
                    min(
                        game_ball_x + 35,
                        400
                    )
                )

                if boy2_x < target_x - 6:

                    boy2_x += orange_ai_speed
                    boy2_moving = True

                elif boy2_x > target_x + 6:

                    boy2_x -= orange_ai_speed
                    boy2_moving = True

                # keep Orange in defensive area
                boy2_x = max(
                    100,
                    min(
                        boy2_x,
                        400
                    )
                )

                # cooldown
                if orange_defense_cooldown > 0:
                    orange_defense_cooldown -= 1

                distance_x = abs(
                    game_ball_x - boy2_x
                )

                distance_y = abs(
                    game_ball_y - (-150)
                )

                # Orange blocks and kicks ball
                # back toward Blue.
                if (
                    distance_x < 38
                    and distance_y < 55
                    and ball_velocity_x > 0
                    and orange_defense_cooldown == 0
                ):

                    game_ball_x = (
                        boy2_x - 42
                    )

                    ball_velocity_x = -10
                    ball_velocity_y = 8

                    orange_defense_cooldown = 30

            else:

                if orange_defense_cooldown > 0:
                    orange_defense_cooldown -= 1

            # =================================================
            # BALL PHYSICS
            # =================================================
            if ball_in_game:

                game_ball_x += ball_velocity_x
                game_ball_y += ball_velocity_y

                # gravity
                ball_velocity_y -= 0.45

                # ground bounce
                if game_ball_y < -155:

                    game_ball_y = -155

                    if abs(ball_velocity_y) > 1.2:

                        ball_velocity_y *= -0.65

                    else:

                        ball_velocity_y = 0

                # =================================================
                # LEFT GOAL
                # =================================================
                if game_ball_x < -470:

                    if (
                        -170
                        < game_ball_y
                        < -90
                    ):

                        orange_score += 1

                        show_goal_message(
                            "GOAL! ORANGE SCORES!"
                        )

                    reset_game_ball()

                # =================================================
                # RIGHT GOAL
                # =================================================
                elif game_ball_x > 470:

                    if (
                        -170
                        < game_ball_y
                        < -90
                    ):

                        blue_score += 1

                        show_goal_message(
                            "GOAL! BLUE SCORES!"
                        )

                    reset_game_ball()

                ball.goto(
                    game_ball_x,
                    game_ball_y
                )

            else:

                ball.goto(
                    game_ball_x,
                    game_ball_y
                )

    else:

        # =================================================
        # NORMAL AUTOMATIC FOOTBALL
        # =================================================
        goal_message.clear()

        start_x = boy1_x
        end_x = boy2_x

        progress += (
            0.025 * direction
        )

        if progress >= 1:

            progress = 1
            direction = -1

        elif progress <= 0:

            progress = 0
            direction = 1

        ball_x = (
            start_x
            + (end_x - start_x)
            * progress
        )

        ball_y = (
            -155
            + arc_height * 4
            * progress
            * (1 - progress)
        )

        ball.goto(
            ball_x,
            ball_y
        )

        score_text.clear()

    # =====================================================
    # UPDATE SCREEN
    # =====================================================
    screen.update()

    screen.ontimer(
        animate,
        40
    )

# =========================================================
# START
# =========================================================
draw_tree(
    -420,
    -240
)

draw_tree(
    380,
    -240
)

draw_boy(
    boy1,
    boy1_x,
    boy_y,
    "blue"
)

draw_boy(
    boy2,
    boy2_x,
    boy_y,
    "orange"
)

draw_windows(False)
draw_door()

animate()

turtle.done()
