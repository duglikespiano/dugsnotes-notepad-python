import time

for i in range(5):
    print(i, flush=True)  # flush: send it now, don't hold it back
    time.sleep(1)
