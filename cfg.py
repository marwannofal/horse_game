"""
Game configuration (paths, screen size, FPS, theme colors).
"""

import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# Screen
SCREENSIZE = (600, 150)
FPS = 60

# Audio
AUDIO_PATHS = {
    "die": os.path.join(BASE_DIR, "resources/audios/die.wav"),
    "jump": os.path.join(BASE_DIR, "resources/audios/jump.wav"),
    "point": os.path.join(BASE_DIR, "resources/audios/point.wav"),
}

# Images
IMAGE_PATHS = {
    "cacti": [
        os.path.join(BASE_DIR, "resources/images/cacti-big.png"),
        os.path.join(BASE_DIR, "resources/images/cacti-small.png"),
    ],
    "cloud": os.path.join(BASE_DIR, "resources/images/cloud.png"),

    # Horse sprite sheets (you must add these files)
    "horse": [
        os.path.join(BASE_DIR, "resources/images/horse_run.png"),
        os.path.join(BASE_DIR, "resources/images/horse_duck.png"),
    ],

    # Cowboy / desert parallax background (you must add these files)
    "bg_sky": os.path.join(BASE_DIR, "resources/images/desert_sky.png"),
    "bg_far": os.path.join(BASE_DIR, "resources/images/desert_far.png"),
    "bg_near": os.path.join(BASE_DIR, "resources/images/desert_near.png"),

    "gameover": os.path.join(BASE_DIR, "resources/images/gameover.png"),
    "ground": os.path.join(BASE_DIR, "resources/images/ground.png"),
    "numbers": os.path.join(BASE_DIR, "resources/images/numbers.png"),
    "ptera": os.path.join(BASE_DIR, "resources/images/ptera.png"),
    "replay": os.path.join(BASE_DIR, "resources/images/replay.png"),
}

# Theme colors (more desert-like)
BACKGROUND_COLOR = (245, 236, 210)  # warm sand
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)

# Speed control
MIN_SPEED = 6
MAX_SPEED = 22
SPEED_STEP = 1
DEFAULT_SPEED = 10
