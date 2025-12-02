import math
import random
import time

from pythonosc import udp_client

osc_client = udp_client.SimpleUDPClient("127.0.0.1", 1338)

LOWER = -2.0
UPPER = 2.0
STEP_SIZE = 0.02

def brownian_step(value, step_size, low, high):
    # random step
    value += random.uniform(-step_size, step_size)

    # clamp to limits
    if value < low:
        value = low
    elif value > high:
        value = high

    return value

# Example usage:
val = 0.5
while True:
    val = brownian_step(val, step_size=STEP_SIZE, low=LOWER, high=UPPER)
    diversity = math.sin(time.time()) * 1.5 + 0.5
    osc_client.send_message("/input", val)
    osc_client.send_message("/diversity", float(diversity))
    print(val)
    time.sleep(0.05)
