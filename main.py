from functions import *
from ultralytics import YOLO
import cv2
from pynput import keyboard, mouse
import pygetwindow as gw
import pyautogui
import time

TARGET_WINDOW = "Plants vs. Zombies"
activeCoinAI = False
displayResults = False

# PyAutoGUI speed + safety settings
pyautogui.PAUSE = 0
pyautogui.MINIMUM_DURATION = 0
pyautogui.MINIMUM_SLEEP = 0
pyautogui.FAILSAFE = False

last_toggle_time = 0  # debounce timer


def is_target_window_active():
    try:
        active_window = gw.getActiveWindow()
        return active_window and TARGET_WINDOW == active_window.title
    except:
        return False


def on_press(key):
    global activeCoinAI

    if not is_target_window_active():
        return

    try:
        print(f"Key {key.char} pressed in {TARGET_WINDOW}!")
        if key.char == '1':
            activeCoinAI = not activeCoinAI
            print("activeCoinAI:", activeCoinAI)
    except AttributeError:
        print(f"Special key {key} pressed in {TARGET_WINDOW}!")


def on_click(x, y, button, pressed):
    global activeCoinAI, last_toggle_time

    if not pressed:
        return

    if not is_target_window_active():
        return

    if button == mouse.Button.right:
        now = time.time()
        if now - last_toggle_time < 0.3:
            return  # debounce

        activeCoinAI = not activeCoinAI
        last_toggle_time = now
        print("Right click toggled activeCoinAI:", activeCoinAI)


# Start listeners
keyboard_listener = keyboard.Listener(on_press=on_press)
mouse_listener = mouse.Listener(on_click=on_click)

keyboard_listener.start()
mouse_listener.start()

print("Listening to keyboard + mouse.")

# Load YOLO model
model = YOLO("runs/detect/train5/weights/best.pt")
print("Model loaded.")

while True:
    if activeCoinAI:
        bounds = get_window_bounds(TARGET_WINDOW)
        frame = capture_window(bounds)

        results = model(frame, conf=0.75)

        if displayResults:
            annotated = results[0].plot()
            cv2.imshow("YOLO Detection", annotated)

        for box in results[0].boxes.xywh[:1]:
            x_center, y_center, width, height = box

            x = int(bounds["left"] + x_center)
            y = int(bounds["top"] + y_center)

            pyautogui.moveTo(x, y)
            pyautogui.click()

            # Move mouse back to center of window
            pyautogui.moveTo(
                int(bounds["left"] + bounds["width"] / 2),
                int(bounds["top"] + bounds["height"] / 2)
            )

    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

cv2.destroyAllWindows()

keyboard_listener.join()
mouse_listener.join()
