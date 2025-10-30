# {{APP_NAME}} - MonaOS Application
from badgeware import screen, brushes, shapes, io, PixelFont
import math

# Global state
frame = 0

def init():
    """
    Called once when app launches.
    Use this to:
    - Load fonts
    - Load images
    - Initialize state
    - Set up resources
    """
    try:
        screen.font = PixelFont.load("/system/assets/fonts/ark.ppf")
    except:
        pass  # Use default font if custom font not available

def update():
    """
    Called every frame by MonaOS (~30 FPS).
    This is your main game loop.
    """
    global frame

    # Clear screen with background color
    screen.brush = brushes.color(20, 40, 60)
    screen.clear()

    # TODO: Draw your content here
    # Example: Display app title
    screen.brush = brushes.color(255, 255, 255)
    screen.text("{{APP_NAME}}", 40, 40)

    # TODO: Add animations using 'frame' counter
    # Example: Animated circle
    radius = 10 + int(math.sin(frame / 20) * 5)
    screen.brush = brushes.color(100, 200, 255)
    screen.draw(shapes.circle(80, 60, radius))

    # TODO: Handle button inputs
    if io.BUTTON_A in io.pressed:
        # Button A was just pressed
        pass

    if io.BUTTON_B in io.pressed:
        # Button B was just pressed
        pass

    if io.BUTTON_C in io.pressed:
        # Button C was just pressed
        pass

    if io.BUTTON_UP in io.pressed:
        # UP button was just pressed
        pass

    if io.BUTTON_DOWN in io.pressed:
        # DOWN button was just pressed
        pass

    # Increment frame counter
    frame += 1

def on_exit():
    """
    Called when user presses HOME to return to MonaOS menu.
    Use this to:
    - Save state
    - Clean up resources
    - Store preferences
    """
    pass
