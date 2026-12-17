import json
import socket
import subprocess
import time
import psutil

client = socket.socket()
client.connect(("127.0.0.1", 5050))

macmon = subprocess.Popen(["macmon", "pipe", "-i", "1000"], stdout=subprocess.PIPE)
start = time.monotonic()  # Remember the start time

for line in macmon.stdout:
    if time.monotonic() - start >= 10:  # NEW: 10 seconds passed?
        break  # Leave the loop

    info = json.loads(line)
    msg = {
        "machine": "my-PC",
        "temp": round(info["temp"]["cpu_temp_avg"], 1),  # °C
        "cpu": psutil.cpu_percent(),  # %
        "ram": psutil.virtual_memory().percent,  # %
    }
    client.sendall((f"{json.dumps(msg)}\n").encode("utf-8"))

macmon.kill()  # force macmon to stop now
macmon.wait()  # wait until it has really stopped
client.close()  # disconnect from the server
