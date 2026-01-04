# Horse Run 🐎🌵
A Chrome-dino style endless runner with a cowboy/desert vibe — built with **Python + Pygame**.

---

## 🎮 How to Play

You control a horse running through the desert. Avoid obstacles and survive as long as possible to get the highest score.

### Objective
- **Run as far as you can**
- **Avoid obstacles**
- **Beat your high score**

---

## 🕹️ Controls (Keyboard)

| Key | Action |
|---|---|
| `SPACE` or `↑ Up Arrow` | Jump |
| `↓ Down Arrow` (hold) | Duck / crouch |
| `→ Right Arrow` | Increase game speed (harder) |
| `← Left Arrow` | Decrease game speed (easier) |
| `P` | Toggle **Cheat Mode** (invincible / no death on collisions) |
| `ESC` | Close window (or use the window close button) |

---

## 🧠 Cheat Mode (Invincibility)

Press **`P`** at any time to toggle cheat mode:

- ✅ When **ON**: collisions do **NOT** kill you
- ❌ When **OFF**: collisions work normally

> Tip: Use cheat mode to test animations, sprites, speed tuning, and obstacle spawning.

---

## ✨ Features

- Cowboy/desert themed parallax background (multiple layers)
- Horse character with:
  - Run animation
  - Duck animation
  - Jump physics (gravity + jump velocity)
- Random obstacles (cactus + flying enemy)
- Clouds + scrolling ground
- Score + high score tracking (while game is running)
- Speed control with arrow keys
- Cheat mode toggle (invincibility)

---

## 📦 Requirements

- **Python 3.9+** (recommended 3.10/3.11)
- **Pygame**

---

## 🗂️ Project Structure (Important Files)

```
Game7/
│
├── Game7.py                  # Main game runner
├── cfg.py                    # Configuration + paths
│
├── modules/
│   ├── __init__.py
│   ├── interfaces/
│   │   ├── gamestart.py
│   │   └── gameend.py
│   └── sprites/
│       ├── __init__.py
│       ├── horse.py
│       ├── obstacle.py
│       └── scene.py
│
└── resources/
    ├── audios/
    │   ├── die.wav
    │   ├── jump.wav
    │   └── point.wav
    └── images/
        ├── horse_run.png
        ├── horse_duck.png
        ├── desert_far.png
        ├── desert_near.png
        ├── cloud.png
        ├── ground.png
        ├── cacti-big.png
        ├── cacti-small.png
        ├── ptera.png
        ├── numbers.png
        ├── replay.png
        └── gameover.png
```

---

## ✅ Installation & Setup

### 1) Check Python Version
Run:

```bash
python --version
```

You should see something like:
```
Python 3.10.x
```

---

## 🪟 Windows Setup

### 1) Create a Virtual Environment
Go to the project folder:

```powershell
cd C:\path\to\Game7
```

Create venv:

```powershell
python -m venv .venv
```

Activate it:

```powershell
.venv\Scripts\activate
```

You should see `(.venv)` in the terminal.

---

### 2) Install Requirements
```powershell
pip -r install requirements.txt
```

---

### 3) Run the Game
```powershell
python Game7.py
```

---

## 🐧 Linux Setup (Ubuntu/Debian)

### 1) Install Python + venv (if missing)
```bash
sudo apt update
sudo apt install -y python3 python3-venv python3-pip
```

---

### 2) Create and Activate Virtual Environment
```bash
cd path/to/the/Game7
python3 -m venv .venv
source .venv/bin/activate
```

---

### 3) Install Requirements
```bash
pip -r install requirements.txt
```

---

### 4) Run the Game
```bash
python Game7.py
```

---

## 🧾 Optional: Create `requirements.txt`

If you want a clean dependency file, create `requirements.txt` in the root:

```txt
pygame>=2.5.0
```

Install from it:

```bash
pip install -r requirements.txt
```

---

## 🛠️ Troubleshooting

### ❌ `ModuleNotFoundError: No module named 'pygame'`
You didn’t install pygame in the active environment.

Fix:
```bash
pip install pygame
```

Make sure venv is activated first.

---

### ❌ Images/Sounds not loading
Make sure you run the game **from the project root**:

✅ Correct:
```bash
cd path/to/the/Game7
python Game7.py
```

Also confirm files exist in:
`resources/images/` and `resources/audios/`

---

### ❌ Black screen / no sprites
Check that these files exist (minimum):
- `resources/images/horse_run.png`
- `resources/images/horse_duck.png`
- `resources/images/desert_far.png`
- `resources/images/desert_near.png`
- `resources/images/ground.png`

---

## 🧩 Notes About Sprites

### Horse sprite sheets
- `horse_run.png`: **5 frames** in one row
- `horse_duck.png`: **2 frames** in one row
- Background should be **transparent** (recommended)

If the horse looks misaligned, adjust sprite sizes inside `horse.py` (run_size / duck_size).

---

## 📌 Tips for Best Gameplay
- Increase speed gradually using `→`
- Ducking is important for flying obstacles
- Use cheat mode (`P`) for testing and tuning

---

## 📄 License

This project is licensed under the MIT License. See [LICENSE](LICENSE) for details.


## Enjoy the ride 🤠🐎
#### MADE WITH LOVE BY MARWAN NOFAL