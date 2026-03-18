import tkinter as tk
from threading import Thread
from modules.detector import start_detection
from main import process_screenshot, SCREENSHOT_FOLDER

running = False
observer_thread = None

def start_app():
    global running, observer_thread
    if not running:
        running = True
        status_label.config(text="Status: Running", fg="green")

        observer_thread = Thread(
            target=start_detection,
            args=(SCREENSHOT_FOLDER, process_screenshot),
            daemon=True
        )
        observer_thread.start()

def stop_app():
    global running
    running = False
    status_label.config(text="Status: Stopped", fg="red")
    # Note: watchdog doesn't stop easily, so basic stop only UI-level

# GUI Window
root = tk.Tk()
root.title("Screenshot Privacy App")
root.geometry("300x200")

title = tk.Label(root, text="Screenshot Protection", font=("Arial", 14))
title.pack(pady=10)

status_label = tk.Label(root, text="Status: Stopped", fg="red")
status_label.pack(pady=10)

start_btn = tk.Button(root, text="Start", command=start_app, width=15)
start_btn.pack(pady=5)

stop_btn = tk.Button(root, text="Stop", command=stop_app, width=15)
stop_btn.pack(pady=5)

root.mainloop()