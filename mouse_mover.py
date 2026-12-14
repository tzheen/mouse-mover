
import pyautogui
import time

# Configuration
IDLE_TIMEOUT = 120       # 3 minutes
MOVE_INTERVAL = 5        # Move every 5 seconds
CHECK_INTERVAL = 0.1     # Check mouse every 0.1 seconds
MOVE_DURATION = 0.1      # Duration of each small movement

is_active = False

last_position = pyautogui.position()
last_activity_time = time.monotonic()
next_move_time = 0

print("==============================")
print("       AUTO MOUSE MOVER")
print("==============================")
print("Idle time : 2 minutes")
print("Move      : Every 5 seconds")
print("Stop      : When human moves mouse")
print("Exit      : Ctrl + C")
print("==============================")
print("Waiting for mouse inactivity...")


try:
    while True:
        current_position = pyautogui.position()
        current_time = time.monotonic()

        # 1. Detect human mouse movement
        if current_position != last_position:

            if is_active:
                print("\n🔴 Human movement detected!")
                print("Auto Mouse Mover: OFF")

            is_active = False
            last_activity_time = current_time

            last_position = current_position

        # 2. Activate after 3 minutes of inactivity
        if not is_active:
            idle_time = current_time - last_activity_time

            if idle_time >= IDLE_TIMEOUT:
                is_active = True
                next_move_time = current_time

                print("\n🟢 2 minutes inactive!")
                print("Auto Mouse Mover: ON")

        # 3. Move mouse automatically
        if is_active and current_time >= next_move_time:

            x, y = pyautogui.position()

            # Move slightly to the right
            pyautogui.moveTo(
                x + 1,
                y,
                duration=MOVE_DURATION
            )

            time.sleep(0.15)

            # Check whether a human moved the mouse
            current_position = pyautogui.position()

            if current_position == (x + 1, y):

                # Return to original position
                pyautogui.moveTo(
                    x,
                    y,
                    duration=MOVE_DURATION
                )

                print("Mouse moved automatically!")

            else:
                # Human movement detected during auto movement
                print("\n🔴 Human movement detected!")
                print("Auto Mouse Mover: OFF")

                is_active = False
                last_activity_time = time.monotonic()

            # Update position to avoid detecting our own movement
            last_position = pyautogui.position()

            next_move_time = time.monotonic() + MOVE_INTERVAL

        time.sleep(CHECK_INTERVAL)

except KeyboardInterrupt:
    print("\n\nMouse mover stopped.")
