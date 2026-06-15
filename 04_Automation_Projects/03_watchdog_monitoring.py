import os
import shutil
from watchdog.events import FileSystemEventHandler
from watchdog.observers import Observer


WATCH_FOLDER = os.path.expanduser("~/Downloads/PYTHON/")
folder_extension_mapping ={
    ".png": "Images",
    ".pdf": "PDFs",
    ".txt": "TextFiles"
}

class MyEventHandler(FileSystemEventHandler):
    def on_created(self, event):
       
        
        file_path = event.src_path # full file name it gives
        if os.path.isdir(file_path):
            return
        print(f"filepath-{file_path}")
        ext = os.path.splitext(file_path)[1].lower()
        filename = os.path.basename(file_path)
        destination_folder = folder_extension_mapping.get(ext,"Others")
        full_dest = os.path.join(WATCH_FOLDER,destination_folder)
        move_to = os.path.join(full_dest,filename)
        print(f"move to- {move_to}")
        os.makedirs(full_dest,exist_ok= True)
        try:
            shutil.move(file_path,move_to)
        except:
             print("Failed to move")



if __name__ == "__main__":
    print(f"Watching folder {WATCH_FOLDER}...")
    event_handler = MyEventHandler()
    observer = Observer()
    observer.schedule(event_handler, path = WATCH_FOLDER,recursive= False)
    observer.start()

    try:   
        while True:
            pass
    except KeyboardInterrupt:
            observer.stop()
    observer.join()


