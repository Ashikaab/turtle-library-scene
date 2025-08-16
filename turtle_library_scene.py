import turtle as t

# Function to draw a rectangle
def draw_rectangle(x, y, width, height, color):
    t.penup()
    t.goto(x, y)
    t.pendown()
    t.fillcolor(color)
    t.begin_fill()
    for _ in range(2):
        t.forward(width)
        t.left(90)
        t.forward(height)
        t.left(90)
    t.end_fill()

# 1. Bookshelf
def draw_bookshelf(x, y, width, height):
    # Frame
    draw_rectangle(x, y, width, height, "saddlebrown")
    # Shelves
    shelf_count = 3
    spacing = height / shelf_count
    for i in range(1, shelf_count):
        draw_rectangle(x, y + i * spacing, width, 5, "black")

# 2. Book
def draw_book(x, y, width, height, color):
    draw_rectangle(x, y, width, height, color)

# 3. Table
def draw_table(x, y):
    table_width = 100
    table_height = 50
    leg_height = 40
    leg_width = 10
    # Table top
    draw_rectangle(x - table_width / 2, y, table_width, table_height, "peru")
    # Legs
    draw_rectangle(x - table_width / 2, y - leg_height, leg_width, leg_height, "peru")
    draw_rectangle(x + table_width / 2 - leg_width, y - leg_height, leg_width, leg_height, "peru")
    draw_rectangle(x - table_width / 2, y - leg_height, leg_width, leg_height, "peru")
    draw_rectangle(x + table_width / 2 - leg_width, y - leg_height, leg_width, leg_height, "peru")

# 4. Lamp
def draw_lamp(x, y):
    # Base
    t.penup()
    t.goto(x, y)
    t.pendown()
    t.fillcolor("gray")
    t.begin_fill()
    t.circle(10)
    t.end_fill()
    # Stem
    draw_rectangle(x - 2, y, 4, 40, "gray")
    # Shade
    t.penup()
    t.goto(x - 20, y + 40)
    t.pendown()
    t.fillcolor("yellow")
    t.begin_fill()
    for _ in range(3):
        t.forward(40)
        t.left(120)
    t.end_fill()

# 5. Scene
def draw_scene():
    t.speed(0)
    t.bgcolor("lightblue")

    # Bookshelf
    draw_bookshelf(-200, -100, 120, 200)

    # Books on shelf
    colors = ["red", "blue", "green", "purple", "orange"]
    y_positions = [-100 + 200/3, -100 + (200/3)*2]
    for shelf_y in y_positions:
        x_pos = -200
        for color in colors:
            draw_book(x_pos + 5, shelf_y + 5, 15, 50, color)
            x_pos += 18

    # Table
    draw_table(50, -50)

    # Lamp
    draw_lamp(50, 0)

    t.hideturtle()
    t.done()

# Run the scene
draw_scene()
