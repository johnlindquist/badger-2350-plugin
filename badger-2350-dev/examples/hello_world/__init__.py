# Hello World App for Badger 2350
from badgeware import screen, brushes, shapes, io, PixelFont
import math

# Animation state
frame = 0
colors = [
    (255, 100, 100),  # Red
    (100, 255, 100),  # Green
    (100, 100, 255),  # Blue
    (255, 255, 100),  # Yellow
    (255, 100, 255),  # Magenta
    (100, 255, 255),  # Cyan
]

def init():
    """Called once when app launches"""
    # Load a nice font if available, otherwise use default
    try:
        screen.font = PixelFont.load("/system/assets/fonts/ark.ppf")
    except:
        pass

def update():
    """Called every frame by MonaOS"""
    global frame

    # Clear screen with dark blue background
    screen.brush = brushes.color(20, 30, 50)
    screen.clear()

    # Animate color cycling
    color_index = (frame // 30) % len(colors)
    r, g, b = colors[color_index]

    # Draw animated circle
    circle_x = 80 + int(math.sin(frame / 20) * 30)
    circle_y = 40
    screen.brush = brushes.color(r, g, b)
    screen.draw(shapes.circle(circle_x, circle_y, 15))

    # Draw "Hello World!" text
    screen.brush = brushes.color(255, 255, 255)
    screen.text("Hello World!", 30, 65)

    # Draw instructions
    screen.brush = brushes.color(180, 180, 180)
    screen.text("Press A/B/C", 30, 85)

    # Button interaction feedback
    if io.BUTTON_A in io.pressed:
        screen.brush = brushes.color(255, 100, 100)
        screen.text("Button A!", 40, 100)
    elif io.BUTTON_B in io.pressed:
        screen.brush = brushes.color(100, 255, 100)
        screen.text("Button B!", 40, 100)
    elif io.BUTTON_C in io.pressed:
        screen.brush = brushes.color(100, 100, 255)
        screen.text("Button C!", 40, 100)

    frame += 1

def on_exit():
    """Called when returning to menu"""
    pass
