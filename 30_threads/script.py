import os
import multiprocessing
import threading

numbers = []


def add():
    numbers.append(1)
    print("inside add:", numbers, "| process:", os.getpid())


if __name__ == "__main__":
    t = threading.Thread(target=add)
    t.start()
    t.join()  # wait for it to finish
    print("after thread:", numbers)

    p = multiprocessing.Process(target=add)
    p.start()
    p.join()
    print("after process:", numbers)
