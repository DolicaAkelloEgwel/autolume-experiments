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

class Oscillator:
    def __init__(self, min = 0.0, max = 1.0, speed = 0.5, name=""):
        self.fact = (max - min) * 0.5
        self.offset = (min + self.fact)
        self.speed = speed
        self.name = name
    def send_message(self):
        val = math.sin(time.time() * self.speed) * self.fact + self.offset
        osc_client.send_message(f"/{self.name}", val)

diversity = Oscillator(0.8, 2.0, 0.5, "diversity")

# Example usage:
val = 0.5
while True:
    val = brownian_step(val, step_size=STEP_SIZE, low=LOWER, high=UPPER)
    # diversity = math.sin(time.time() * 0.5) * 0.5 + 0.5
    rotate = math.sin(time.time() * 0.25) * 45
    dilate = math.sin(time.time() * 0.25) * 7.5 + 7.5
    binary_thresh = math.sin(time.time() * 0.25) * 2.5 + 2.5
    scalar_multiply = math.sin(time.time() * 0.25) * 3 + 5

    osc_client.send_message("/scale", val)
    diversity.send_message()
    osc_client.send_message("/randomize", int(random.randint(1,20) == 2))
    osc_client.send_message("/rotate", rotate)
    osc_client.send_message("/dilate", dilate)
    osc_client.send_message("/binary_thresh", binary_thresh)
    osc_client.send_message("/scalar_multiply", scalar_multiply)

    print(val)
    time.sleep(0.1)
