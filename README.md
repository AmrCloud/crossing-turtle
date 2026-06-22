# 🐢 Crossing Turtle
> *A Python turtle game where you dodge traffic and level up — built with the Turtle graphics library.*

---

## 📖 Overview

Cross the road as a turtle while dodging oncoming cars. Every time you successfully cross, the cars get faster — how far can you go?

A simple arcade-style game built as part of the **100 Days of Code** challenge using Python's built-in `turtle` library.

![Screenshot 1](assets/screenshot1.png)
![Screenshot 2](assets/screenshot2.png)

---

## 🎮 How to Play

| Key | Action |
|-----|--------|
| `↑` Arrow Up | Move turtle forward |

- **Reach the top** of the screen to complete a level
- **Avoid the cars** — getting hit ends the game
- Each level the cars get **faster**

---

## 🏗️ Project Structure

```
crossing-turtle/
│
├── assets/
├── main.py              # Game loop & logic
├── cars.py              # Car class & movement
├── player.py            # Player (turtle) class
└── scoreboard.py        # Level display & game over
```

---

## 🧩 Classes

### 🚗 Car Class

- Inherits from `Turtle`
- Pen lifted to avoid drawing trails
- Spawns at a random Y position between `-250` and `250`
- Spawns at a random X position between `330` and `500`
- Picks a random color from a predefined color list
- Speed scales with the current level
- Stretched into a car-like rectangular shape
- Has a `move_car()` method to drive left across the screen

### 🐢 Player Class

- Inherits from `Turtle`
- Spawns at `(0, -280)`
- Turtle shape, facing 90° (upward)
- Pen lifted to avoid drawing trails
- Has an `up()` method to move forward
- Has a `pos_reset()` method to return to spawn after crossing

### 📊 Scoreboard Class

- Inherits from `Turtle`
- Turtle hidden by default
- Tracks the current level
- `write_level()` — displays the current level on screen
- `write_game_over()` — displays "Game Over" on collision

---

## ⚙️ Game Logic

- [x] Screen setup at `600 x 600`
- [x] Animation set to `0` (manual update via `screen.update()`)
- [x] Screen closes on click
- [x] Player and scoreboard objects initialized
- [x] Key listener bound to `↑` arrow
- [x] Game loop with `sleep(0.1)` per frame
- [x] Cars spawn on a timer (not every frame)
- [x] Car speed increases each level
- [x] Collision detection between player and cars
- [ ] Clean game over screen with restart option

---

## 🚀 Getting Started

```bash
# Clone the repo
git clone https://github.com/your-username/crossing-turtle.git

# Run the game
python main.py
```

> No external dependencies required — uses Python's built-in `turtle` module.

---

*Built with 🐍 Python as part of the 100 Days of Code challenge.*
