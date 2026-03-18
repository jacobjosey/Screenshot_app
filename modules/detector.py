import time
from watchdog.observers import Observer
from watchdog.events import FileSystemEventHandler

class ScreenshotDetector(FileSystemEventHandler):

    def __init__(self, callback):
        self.callback = callback

    def on_created(self, event):
        if event.is_directory:
            return

        if event.src_path.lower().endswith(('.png', '.jpg', '.jpeg')):
            print(" Screenshot detected")
            time.sleep(1)
            self.callback(event.src_path)


def start_detection(folder_path, callback):
    observer = Observer()
    observer.schedule(ScreenshotDetector(callback), folder_path, recursive=False)
    observer.start()

    print(" Monitoring screenshots folder...")

    try:
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        observer.stop()

    observer.join()
