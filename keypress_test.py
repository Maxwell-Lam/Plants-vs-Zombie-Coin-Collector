from pynput import keyboard
import pygetwindow as gw

TARGET_WINDOW = "Plants vs. Zombies"

def is_target_window_active():
    try:
        active_window = gw.getActiveWindow()
        return (TARGET_WINDOW == active_window.title)
    except:
        return False 

def on_press(key):
    if is_target_window_active():
        try:
           print(f"Key {key.char} pressed in {TARGET_WINDOW}!")
        except AttributeError:
            print(f"Special key {key} pressed in {TARGET_WINDOW}!")

# Start the listener
listener = keyboard.Listener(on_press=on_press)
listener.start()





from functions import *

# clear_directory("images")

# Example usage
# while(True):
#     bounds = get_window_bounds("Plants vs. Zombies")
#     screenshot_from_bounds(bounds)
#     print(bounds)
#     time.sleep(1)

from ultralytics import YOLO
import cv2

# Load your trained model
model = YOLO("runs/detect/train5/weights/best.pt")

while True:
    bounds = get_window_bounds("Plants vs. Zombies")
    frame = capture_window(bounds)

    results = model(frame, conf=0.75)
    #print(results[0].boxes)
    annotated = results[0].plot()

    cv2.imshow("YOLO Detection", annotated)

    # Press Q to quit
    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

cv2.destroyAllWindows()

listener.join() 
print("hello")
