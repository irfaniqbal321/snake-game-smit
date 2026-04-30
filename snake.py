import pygame
import random
import sys
import os

pygame.init()

# 🔊 Sound (NO FILE NEEDED)
def play_eat_sound():
    try:
        import winsound
        winsound.Beep(800, 120)
    except:
        pass

# Screen setup
WIDTH, HEIGHT = 600, 400
BLOCK_SIZE = 20

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Snake Game - Wrap + High Score")

WHITE = (255, 255, 255)
GREEN = (0, 200, 0)
RED = (200, 0, 0)
BLACK = (0, 0, 0)

clock = pygame.time.Clock()
speed = 10
font = pygame.font.SysFont(None, 35)

# ---------------- HIGH SCORE ----------------

def load_high_score():
    if os.path.exists("highscore.txt"):
        with open("highscore.txt", "r") as f:
            return int(f.read())
    return 0

def save_high_score(score):
    with open("highscore.txt", "w") as f:
        f.write(str(score))

high_score = load_high_score()

# ---------------- TEXT ----------------

def draw_text(text, color, x, y):
    img = font.render(text, True, color)
    screen.blit(img, (x, y))

# ---------------- GAME LOOP ----------------

def game_loop():
    global speed, high_score

    snake = [(100, 100)]
    direction = "RIGHT"

    food = (
        random.randrange(0, WIDTH, BLOCK_SIZE),
        random.randrange(0, HEIGHT, BLOCK_SIZE)
    )

    score = 0
    paused = False

    running = True
    while running:

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_UP and direction != "DOWN":
                    direction = "UP"
                elif event.key == pygame.K_DOWN and direction != "UP":
                    direction = "DOWN"
                elif event.key == pygame.K_LEFT and direction != "RIGHT":
                    direction = "LEFT"
                elif event.key == pygame.K_RIGHT and direction != "LEFT":
                    direction = "RIGHT"
                elif event.key == pygame.K_p:
                    paused = not paused

        if paused:
            screen.fill(BLACK)
            draw_text("PAUSED", WHITE, WIDTH//2 - 50, HEIGHT//2)
            pygame.display.update()
            continue

        # ---------------- MOVE ----------------
        head_x, head_y = snake[0]

        if direction == "UP":
            head_y -= BLOCK_SIZE
        elif direction == "DOWN":
            head_y += BLOCK_SIZE
        elif direction == "LEFT":
            head_x -= BLOCK_SIZE
        elif direction == "RIGHT":
            head_x += BLOCK_SIZE

        # ---------------- WRAP AROUND WALLS ----------------
        if head_x < 0:
            head_x = WIDTH - BLOCK_SIZE
        elif head_x >= WIDTH:
            head_x = 0

        if head_y < 0:
            head_y = HEIGHT - BLOCK_SIZE
        elif head_y >= HEIGHT:
            head_y = 0

        new_head = (head_x, head_y)

        # ---------------- SELF COLLISION ONLY GAME OVER ----------------
        if new_head in snake:
            game_over(score)

        snake.insert(0, new_head)

        # ---------------- FOOD ----------------
        if new_head == food:
            score += 1
            speed += 0.5
            play_eat_sound()

            food = (
                random.randrange(0, WIDTH, BLOCK_SIZE),
                random.randrange(0, HEIGHT, BLOCK_SIZE)
            )
        else:
            snake.pop()

        # ---------------- DRAW ----------------
        screen.fill(BLACK)

        for block in snake:
            pygame.draw.rect(screen, GREEN, (*block, BLOCK_SIZE, BLOCK_SIZE))

        pygame.draw.rect(screen, RED, (*food, BLOCK_SIZE, BLOCK_SIZE))

        draw_text(f"Score: {score}", WHITE, 10, 10)
        draw_text(f"High Score: {high_score}", WHITE, 10, 40)

        pygame.display.update()
        clock.tick(speed)

# ---------------- GAME OVER ----------------

def game_over(score):
    global high_score

    if score > high_score:
        high_score = score
        save_high_score(high_score)

    while True:
        screen.fill(BLACK)

        draw_text("GAME OVER", RED, WIDTH//2 - 80, HEIGHT//2 - 40)
        draw_text(f"Your Score: {score}", WHITE, WIDTH//2 - 90, HEIGHT//2)
        draw_text(f"High Score: {high_score}", WHITE, WIDTH//2 - 90, HEIGHT//2 + 30)
        draw_text("R = Restart | Q = Quit", WHITE, 120, HEIGHT//2 + 80)

        pygame.display.update()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_r:
                    game_loop()
                elif event.key == pygame.K_q:
                    pygame.quit()
                    sys.exit()

game_loop()