import sys
import time
import colorsys
from colorama import init

# Initialize Colorama
init()

def rgb_to_ansi(r, g, b):
    return f"\033[38;2;{r};{g};{b}m"

def generate_gradient(length, hue_start):
    gradient = []
    for i in range(length):
        hue = (hue_start + i / length) % 1.0
        r, g, b = [int(c * 255) for c in colorsys.hsv_to_rgb(hue, 1, 1)]
        gradient.append(rgb_to_ansi(r, g, b) + "█")
    return "".join(gradient)

def mood_lamp():
    hue = 0
    try:
        while True:
            gradient_line = generate_gradient(80, hue)
            sys.stdout.write("\r" + gradient_line + "\033[0m")
            sys.stdout.flush()
            hue += 0.01
            time.sleep(0.05)
    except KeyboardInterrupt:
        print("\nMood Lamp stopped.")

if __name__ == "__main__":
    mood_lamp()
