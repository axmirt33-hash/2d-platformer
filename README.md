# 2D Platformer (Pygame + Pygbag)

A 2D side-scrolling platformer and physics sandbox built with **Python**, **Pygame**, and **asyncio**, packaged for the web with **Pygbag**.

## Features

- **Movement & Jumping:** Move left/right with `A` and `D`, jump with `Space`, and switch sprite facing direction (`R1.png`–`R9.png` and flipped left-facing frames).
- **Bouncing Ball Spawner:** Click anywhere on the canvas to spawn a bouncing ball with gravity and ground bounce (`y = 612` floor clamp).
- **Hazard & Respawn Loop:** Touching a spawned ball triggers a **YOU DIED** screen; press `R` to reset the player, clear active balls, and respawn.
- **Browser / WebAssembly Ready:** Runs inside an `async def main()` loop yielding with `await asyncio.sleep(0)` for Pygbag builds.

## Controls

| Key / Input | Action |
| :--- | :--- |
| `A` / `D` | Move left / right |
| `Space` | Jump (when grounded) |
| `Left Click` | Spawn a bouncing ball at cursor position |
| `R` | Respawn after `YOU DIED` |

## Run Locally

1. Make sure you have Python and `pygame` installed:
   ```bash
   pip install pygame
   <img width="608" height="440" alt="Screenshot 2026-12-12 224503" src="https://github.com/user-attachments/assets/cb7b3369-2fd8-45bb-8ec4-540b5ead8dd3" />

