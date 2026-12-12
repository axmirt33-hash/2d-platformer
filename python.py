import pygame
import time

# 1. Get inputs BEFORE opening the Pygame window
u = float(input("Initial velocity (try 400): "))
g = float(input("Gravity (try 980): "))

pygame.init()
screen = pygame.display.set_mode((1024, 768))
clock = pygame.time.Clock()

# Load assets
bossbg = pygame.image.load('bossbg.png').convert()
cr = [pygame.image.load(f'R{k}.png').convert_alpha() for k in range(1, 10)]
cl = [pygame.transform.flip(img, True, False) for img in cr]
standing = pygame.image.load('standing.png').convert_alpha()

# Player state
x, y = 0, 593
speed = 5
walkl = False
walkr = False
walkcount = 0

jump = False
told = 0
j = 0

running = True
while running:
    clock.tick(60)  # Smooth 60 FPS instead of 100ms delay

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE and not jump:
                jump = True
                told = time.perf_counter()

    keys = pygame.key.get_pressed()
    if keys[pygame.K_a]:
        x -= speed
        walkl, walkr = True, False
    elif keys[pygame.K_d]:
        x += speed
        walkr, walkl = True, False
    else:
        walkr, walkl = False, False

    # Update walk animation frame (changes every 4 frames at 60 FPS)
    if walkl or walkr:
        walkcount = (walkcount + 1) % (9 * 4)
    else:
        walkcount = 0

    # Update jump kinematics
    if jump:
        t = time.perf_counter() - told
        j = -u * t + 0.5 * g * (t ** 2)
        if j >= 0 and t > 0:
            j = 0
            jump = False
    else:
        j = 0

    # Render
    screen.blit(bossbg, (0, 0))
    frame_idx = walkcount // 4

    if walkr:
        screen.blit(cr[frame_idx], (x, y + j))
    elif walkl:
        screen.blit(cl[frame_idx], (x, y + j))
    else:
        screen.blit(standing, (x, y + j))

    pygame.display.flip()

pygame.quit()