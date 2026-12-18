import socket

f = open("test.txt", "w")
s = socket.socket()
print(f.fileno(), s.fileno())  # probably 3 4
