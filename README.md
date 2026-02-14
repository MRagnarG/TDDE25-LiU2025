# LiU — TDDE25 Project: Capture the Flag (CTF) (HT 2025)

This repository contains my group programming project for **Linköping University (LiU)** course **TDDE25 — Perspectives to Computer and Software Technology** (Perspektiv på data- och mjukvaruteknik).

Project summary:
- A small **2D “Capture the Flag” tank game**.
- Built in **Python** using **Pygame** (rendering/input) and **Pymunk** (physics).

> Note: Some files are course-provided scaffolding (project template, assets, and test/tool scripts). My contribution is mainly the implemented game features and project work done within the template.

---

## Contents

- **`ctf/`**: The game code and assets
  - `ctf.py`: Program entry point
  - `gamestate.py`, `gameobjects.py`, `maps.py`, `ai.py`, etc.: Core gameplay logic
  - `data/`: Images and map assets
  - `soundfiles/`: Game audio
  - `docs/`: Git/commit guidelines used during the project
- **`user_manual.pdf`**: End-user instructions (how to play)
- **`Features.txt`**: Feature checklist/point breakdown used during the course

---

## Implemented features (high level)

Based on the project notes in `Features.txt`, the game includes features such as:
- Sound and background music
- Hot-seat play
- Score counting + score screen
- Hit points (damage system)
- Recoil
- Fog of war
- Explosions

source setup.sh
python3 ctf.py
