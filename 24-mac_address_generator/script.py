# https://youtu.be/oDOw5tB3Udw?si=K8r5fADBKUZeyzDO&t=27885

#!/usr/bin/env python3

import random


def generate_mac_address():
    mac_address = ""
    count = 0
    characterset = "1234567890abcdef"
    for i in range(1, 12 + 1):
        count = count + 1
        mac_address = mac_address + random.choice(characterset)
        if count == 2:
            mac_address = mac_address + "-"
            count = 0

    mac_address = mac_address[:-1].upper()
    print(mac_address)
    return mac_address


generate_mac_address()
