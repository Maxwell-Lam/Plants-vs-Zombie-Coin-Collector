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
listener.join() 
