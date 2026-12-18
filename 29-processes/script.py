import os
import threading
import time


def work():
    print("thread:", threading.current_thread().name, "| process:", os.getpid())
    time.sleep(30)


for _ in range(3):
    threading.Thread(target=work).start()
