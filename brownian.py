import math
import random
import time

from pythonosc import udp_client

osc_client = udp_client.SimpleUDPClient("127.0.0.1", 1338)

LOWER = 1.2
UPPER = 1.7
STEP_SIZE = 0.01

def brownian_step(value, step_size, low, high):
    # random step
    value += random.uniform(-step_size, step_size)

    # clamp to limits
    if value < low:
        return low
    if value > high:
        return high
    return value

# Example usage:
val = 0.5
while True:
    val = brownian_step(val, step_size=STEP_SIZE, low=LOWER, high=UPPER)
    diversity = math.sin(time.time() * 0.5) * 0.5 + 0.5

    osc_client.send_message("/scale", val)
    osc_client.send_message("/diversity", diversity)
    osc_client.send_message("/randomize", int(random.randint(1,20) == 2))

    print(val)
    time.sleep(0.1)
