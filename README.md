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

##Screenshots


![image alt](https://github.com/axmirt33-hash/2d-platformer/blob/601d3db5fbb0e3be598634a4cd11bd2625032934/Screenshot%202026-12-14%20171222.png)
![image alt](https://github.com/axmirt33-hash/2d-platformer/blob/ed5cc7ea831bdf8e5fc5de3c4ac0d0063dcd2c18/Screenshot%202026-12-14%20171235.png)
![image alt](https://github.com/axmirt33-hash/2d-platformer/blob/ed5cc7ea831bdf8e5fc5de3c4ac0d0063dcd2c18/Screenshot%202026-12-14%20171311.png)
![image alt](https://github.com/axmirt33-hash/2d-platformer/blob/9bfb4cc90073ef37c7a50d2542edb9092ae0e4ac/Screenshot%202026-12-14%20171319.png)
