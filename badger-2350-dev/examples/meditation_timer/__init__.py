# Meditation Timer - A calming breathing exercise app
from badgeware import screen, brushes, shapes, io, PixelFont
import math
import time

# App states
STATE_SELECT = 0   # Duration selection
STATE_RUNNING = 1  # Timer active
STATE_PAUSED = 2   # Timer paused
STATE_COMPLETE = 3 # Session finished

# Global state
state = STATE_SELECT
duration = 5  # minutes
elapsed = 0.0
start_time = None
frame = 0
increment = 1  # Duration adjustment increment (1 or 5 minutes)
completion_timer = 0

def init():
    """Called once when app launches"""
    try:
        screen.font = PixelFont.load("/system/assets/fonts/ark.ppf")
    except:
        pass  # Use default font if ark not available

def update():
    """Called every frame by MonaOS"""
    global state, frame

    if state == STATE_SELECT:
        update_selection_screen()
    elif state == STATE_RUNNING:
        update_running_screen()
    elif state == STATE_PAUSED:
        update_paused_screen()
    elif state == STATE_COMPLETE:
        update_completion_screen()

    frame += 1

def update_selection_screen():
    """Duration selection screen"""
    global state, duration, start_time, elapsed, increment

    # Clear background - dark peaceful blue
    screen.brush = brushes.color(20, 30, 50)
    screen.clear()

    # Title
    screen.brush = brushes.color(150, 200, 255)
    screen.text("Meditation Timer", 20, 20)

    # Current duration - large and centered
    screen.brush = brushes.color(255, 220, 100)
    duration_text = f"{duration} min"
    screen.text(duration_text, 50, 50)

    # Instructions
    screen.brush = brushes.color(180, 180, 180)
    screen.text("UP/DOWN: Adjust", 20, 75)
    screen.text(f"A: ±{increment} min mode", 20, 85)
    screen.text("B: Start", 20, 95)

    # Visual duration indicator (circles)
    for i in range(min(duration, 10)):
        x = 20 + (i % 5) * 12
        y = 105 + (i // 5) * 12
        screen.brush = brushes.color(100, 200, 255)
        screen.draw(shapes.circle(x, y, 3))

    # Handle input
    if io.BUTTON_UP in io.pressed:
        duration = min(30, duration + increment)

    if io.BUTTON_DOWN in io.pressed:
        duration = max(1, duration - increment)

    if io.BUTTON_A in io.pressed:
        # Toggle increment between 1 and 5
        increment = 5 if increment == 1 else 1

    if io.BUTTON_B in io.pressed:
        # Start meditation
        state = STATE_RUNNING
        elapsed = 0.0
        start_time = time.time()

def update_running_screen():
    """Active meditation screen with breathing animation"""
    global state, elapsed, start_time

    # Update elapsed time
    elapsed = time.time() - start_time
    remaining = (duration * 60) - elapsed

    # Check if complete
    if remaining <= 0:
        state = STATE_COMPLETE
        elapsed = duration * 60
        return

    # Clear background - darker during meditation
    screen.brush = brushes.color(10, 20, 40)
    screen.clear()

    # Breathing animation
    draw_breathing_circle()

    # Timer display - top center
    draw_timer(remaining)

    # Breathing phase text
    draw_breathing_phase()

    # Handle input
    if io.BUTTON_B in io.pressed:
        state = STATE_PAUSED

    if io.BUTTON_C in io.pressed:
        state = STATE_SELECT
        elapsed = 0

def update_paused_screen():
    """Paused meditation screen"""
    global state, start_time

    # Clear background
    screen.brush = brushes.color(15, 25, 45)
    screen.clear()

    # Show static breathing circle
    screen.brush = brushes.color(80, 160, 200)
    screen.draw(shapes.circle(80, 60, 25))

    # Timer display
    remaining = (duration * 60) - elapsed
    draw_timer(remaining)

    # Paused text
    screen.brush = brushes.color(255, 220, 100)
    screen.text("PAUSED", 55, 50)

    # Instructions
    screen.brush = brushes.color(180, 180, 180)
    screen.text("B: Resume", 40, 90)
    screen.text("C: Exit", 45, 100)

    # Handle input
    if io.BUTTON_B in io.pressed:
        # Resume - adjust start time to account for pause
        start_time = time.time() - elapsed
        state = STATE_RUNNING

    if io.BUTTON_C in io.pressed:
        state = STATE_SELECT
        elapsed = 0

def update_completion_screen():
    """Completion screen shown after session ends"""
    global state, completion_timer, frame

    # Clear background - peaceful green tint
    screen.brush = brushes.color(20, 40, 30)
    screen.clear()

    # Completion message
    screen.brush = brushes.color(100, 255, 150)
    screen.text("Session Complete!", 15, 25)

    # Show completed duration
    screen.brush = brushes.color(255, 220, 100)
    screen.text(f"{duration} minutes", 35, 45)

    # Pulsing circle animation
    pulse = int(abs(math.sin(frame / 15.0) * 10) + 15)
    screen.brush = brushes.color(100, 255, 150, 150)
    screen.draw(shapes.circle(80, 75, pulse))

    # Instructions
    screen.brush = brushes.color(180, 180, 180)
    screen.text("B: Another session", 15, 95)
    screen.text("C: Change duration", 15, 105)

    # Auto-return counter
    completion_timer += 1
    if completion_timer > 90:  # ~3 seconds at 30fps
        state = STATE_SELECT
        completion_timer = 0

    # Handle input
    if io.BUTTON_B in io.pressed:
        # Start another session with same duration
        state = STATE_RUNNING
        elapsed = 0.0
        start_time = time.time()
        completion_timer = 0

    if io.BUTTON_C in io.pressed:
        state = STATE_SELECT
        completion_timer = 0

def draw_breathing_circle():
    """Draw animated breathing circle"""
    # 4-second breathing cycle (120 frames at 30fps)
    breathing_phase = ((frame % 120) / 120.0) * 2 * math.pi

    # Smooth sine wave oscillation
    scale = 20 + int(math.sin(breathing_phase) * 15)

    # Color shifts slightly with breathing
    color_offset = int(abs(math.sin(breathing_phase)) * 50)

    # Draw outer glow
    screen.brush = brushes.color(50 + color_offset, 150, 200, 100)
    screen.draw(shapes.circle(80, 60, scale + 5))

    # Draw main circle
    screen.brush = brushes.color(100 + color_offset, 200, 255)
    screen.draw(shapes.circle(80, 60, scale))

    # Inner dot for focus
    screen.brush = brushes.color(255, 255, 255)
    screen.draw(shapes.circle(80, 60, 3))

def draw_timer(remaining_seconds):
    """Draw timer display"""
    minutes = int(remaining_seconds) // 60
    seconds = int(remaining_seconds) % 60

    timer_text = f"{minutes}:{seconds:02d}"

    # Timer background
    screen.brush = brushes.color(30, 40, 60, 200)
    screen.draw(shapes.rectangle(50, 5, 60, 20))

    # Timer text
    screen.brush = brushes.color(255, 220, 100)
    screen.text(timer_text, 58, 10)

def draw_breathing_phase():
    """Draw 'Breathe In' or 'Breathe Out' text"""
    # Determine phase (0-0.5 = inhale, 0.5-1 = exhale)
    phase = ((frame % 120) / 120.0)

    if phase < 0.5:
        # Inhale
        text = "Breathe In"
        fade = int(min(phase * 4, (1 - phase) * 4, 1) * 255)
    else:
        # Exhale
        text = "Breathe Out"
        fade = int(min((phase - 0.5) * 4, (1.5 - phase) * 4, 1) * 255)

    screen.brush = brushes.color(150, 200, 255, fade)
    screen.text(text, 45, 100)

def on_exit():
    """Called when returning to menu"""
    pass
