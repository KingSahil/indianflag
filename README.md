# 🇮🇳 Indian Flag Manim Animation

A programmatic, mathematical animation of the National Flag of India (*Tiranga*) waving in realistic wind dynamics, created using **[Manim Community](https://www.manim.community/)** and Python.

Rendered in **9:16 vertical resolution (1080x1920)** — ideal for Instagram Reels, YouTube Shorts, and mobile displays.

---

## ✨ Features

- **🌊 Realistic Wave Physics**: Dynamic multi-harmonic wave simulation with distance-based damping using NumPy trigonometric calculations.
- **☸️ Accurate Ashoka Chakra**: Geometric recreation with exactly 24 spokes, central hub, and rotation animation.
- **📱 9:16 Vertical Format**: Configured natively for 1080x1920 portrait aspect ratio.
- **🎨 Smooth Animation Sequence**:
  - Flagpole growth and base assembly
  - Tricolor cloth expansion from pole to edge
  - Ashoka Chakra drawing & placement
  - Continuous waving cloth physics updater
  - Patriotic title reveal (*"HAPPY INDEPENDENCE DAY"*, *"JAI HIND"*)

---

## 🛠️ Prerequisites & Installation

### 1. Requirements
- **Python** `>= 3.14`
- **[uv](https://docs.astral.sh/uv/)** (recommended package manager)
- **FFmpeg** (required by Manim for video encoding)

### 2. Setup

Clone the repository and install dependencies using `uv`:

```bash
# Sync dependencies in a virtual environment
uv sync
```

---

## 🚀 Rendering the Animation

Run any of the following Manim commands from the project root:

### Quick Preview (Low Quality - 480p @ 15fps)
```bash
manim -pql indianflag.py IndianFlag
```

### Medium Quality (720p @ 30fps)
```bash
manim -pqm indianflag.py IndianFlag
```

### High Definition (1080x1920 @ 60fps)
```bash
manim -pqh indianflag.py IndianFlag
```

### 4K UHD Quality
```bash
manim -pqk indianflag.py IndianFlag
```

> **Flags explanation**:
> - `-p`: Auto-preview video upon completion.
> - `-q<l|m|h|k>`: Quality setting (low, medium, high, 4k).

---

## 📁 Project Structure

```text
indianflag/
├── indianflag.py        # Main Manim Scene and wave physics code
├── pyproject.toml       # Project metadata & dependencies (uv/pip)
├── uv.lock              # Pinned reproducible dependency lockfile
├── .python-version      # Target Python version (3.14)
├── pyrightconfig.json   # VS Code / IDE type checking configuration
├── .gitignore           # Git ignore rules for media, caches, & environments
└── README.md            # Project documentation
```

---

## 👤 Author

- **ProSahil** ([sahilgupta2150@gmail.com](mailto:sahilgupta2150@gmail.com))
