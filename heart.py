import turtle
import time

# --- SCREEN SETUP ---
screen = turtle.Screen()
screen.setup(width=800, height=800)
screen.bgcolor("black")
screen.title("Batman Heart - 100 Days")

t = turtle.Turtle()
t.speed(0) # Fastest speed
t.hideturtle()

# --- FUNCTION TO DRAW THE HEART ---
def draw_heart():
    t.penup()
    t.goto(0, -200)
    t.pendown()
    t.color("red")
    t.begin_fill()
    t.left(140)
    t.forward(224)
    for _ in range(200):
        t.right(1)
        t.forward(2)
    t.left(120)
    for _ in range(200):
        t.right(1)
        t.forward(2)
    t.forward(224)
    t.end_fill()
    t.setheading(0)

# --- FUNCTION TO DRAW BATMAN LOGO ---
def draw_batman():
    t.penup()
    t.goto(0, 15)
    t.pendown()
    t.color("black")
    t.begin_fill()
    # Coordinates for a stylized Batman shape
    t.goto(15, 25)
    t.goto(25, 60)
    t.goto(45, 25)
    t.goto(115, 45)
    t.goto(85, -25)
    t.goto(45, -55)
    t.goto(0, -75)
    t.goto(-45, -55)
    t.goto(-85, -25)
    t.goto(-115, 45)
    t.goto(-45, 25)
    t.goto(-25, 60)
    t.goto(-15, 25)
    t.goto(0, 15)
    t.end_fill()

# --- FUNCTION TO WRITE THE TEXT ---
def write_text(current_color):
    t.penup()
    t.goto(0, -280)
    t.color(current_color)
    t.write("100 DAYS", align="center", font=("Courier", 40, "bold"))

# --- MAIN EXECUTION ---
draw_heart()
draw_batman()

# Text Blinking Animation
colors = ["yellow", "white", "gold"]
try:
    while True:
        for c in colors:
            write_text(c)
            time.sleep(0.5)
except:
    # This prevents errors when closing the window
    print("Animation stopped.")

screen.mainloop()
