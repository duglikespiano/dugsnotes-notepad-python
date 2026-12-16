# https://youtu.be/oDOw5tB3Udw?si=5hPUnhPJNxBsh2mo&t=30238

#!/usr/bin/env python3

import socket

domain_name = "google.com"
try:
    ip = socket.gethostbyname(domain_name)
    print(ip)
except socket.gaierror:
    print("Please provide a valid domain name")
