#Author: Landen Ramsey
#Date: August 27th, 2025
#Title: Racing Simulation game
import pygame as pg
import random

pg.init()
screen = pg.display.set_mode((400, 400))
clock = pg.time.Clock()
car = pg.Rect(190, 360, 20, 40)
barriers = []
score = 0
font = pg.font.Font(None, 36)

# Lane line settings
lane_lines = [pg.Rect(195, y, 10, 40) for y in range(0, 400, 80)]

# create a function that holds the score board and high scores
def load_highscores():
    try:
        with open("highscores.txt", "r") as f:
            return [int(line.strip()) for line in f.readlines()]
    except FileNotFoundError:
        return []
highscores = load_highscores()
def save_highscores(highscores):
    with open("highscores.txt", "w") as f:
        for score in highscores:
            f.write(f"{score}\n")


def reset_game():
    global car, barriers, score, highscores
    # Save current score if it's nonzero
    if score > 0:
        highscores.append(score)
        highscores = sorted(highscores, reverse=True)[:5]  # keep top 5
        save_highscores(highscores)
    # Reset state
    car.topleft = (190, 360)
    barriers.clear()
    score = 0

running = True
while running:
    for event in pg.event.get():
        if event.type == pg.QUIT:
            running = False

    # User input
    keys = pg.key.get_pressed()
    if keys[pg.K_LEFT] and car.left > 100:   # keep inside road
        car.x -= 5
    if keys[pg.K_RIGHT] and car.right < 300: # keep inside road
        car.x += 5

    # Spawn barriers
    spawn_rate = 0.02 + (score * 0.002)
    if random.random() < spawn_rate:
        barriers.append(pg.Rect(random.choice([120, 180, 240]), -40, 40, 40))

    # Move barriers
    for bar in barriers[:]:
        bar.y += 4 + (score // 10)
        if bar.top > 400:
            barriers.remove(bar)
            score += 1
        if car.colliderect(bar):
            reset_game()

    # Move lane lines
    for line in lane_lines:
        line.y += 5
        if line.top > 400:
            line.y = -40

    # Draw visuals
    screen.fill((0, 100, 0))  # green grass
    pg.draw.rect(screen, (50, 50, 50), (100, 0, 200, 400))  # gray road
    for line in lane_lines:
        pg.draw.rect(screen, (255, 255, 255), line)  # white lane lines

    pg.draw.rect(screen, (0, 255, 0), car)  # car
    for bar in barriers:
        pg.draw.rect(screen, (255, 0, 0), bar)  # barriers

    score_text = font.render(f"Score: {score}", True, (255, 255, 255))
    screen.blit(score_text, (10, 10))
    
    # create high scores
    y = 50
    for i, hs in enumerate(highscores):
        hs_text = font.render(f"{i+1}. {hs}", True, (200, 200, 0))
        screen.blit(hs_text, (10, y))
        y += 30

    pg.display.flip()
    clock.tick(60)

pg.quit()

