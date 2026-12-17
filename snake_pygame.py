import pygame
from random import randint

pygame.init()

WIDTH, HEIGHT = 800, 600
TITLE = "SNAKE"
HLOC = "D:\Code\Apps\Snake\highscore.txt"
hscore = int(open(HLOC, "r").read())
screen = pygame.display.set_mode((WIDTH, HEIGHT))
run, stop = True, False
pygame.display.set_caption(f"{TITLE} (High Score: {hscore})")
clock = pygame.time.Clock()

snake_size = 20
speed = 1
length = 0
snake_x, snake_y = [WIDTH // 2 // snake_size], [HEIGHT // 2 // snake_size]
dir_x, dir_y = 0, 0
ndir_x, ndir_y = 0, 0
food_x, food_y = 0, 0

RED = (255, 0, 0)
BLUE = (0, 0, 255)
SCREEN_COLOR = (0, 0, 0)

#functions
def key_press(event):
    global dir_x, dir_y, ndir_x, ndir_y

    if (event == pygame.K_RIGHT or event == pygame.K_d) and dir_x != -1:
        ndir_x, ndir_y = 1, 0
    if (event == pygame.K_LEFT or event == pygame.K_a) and dir_x != 1:
        ndir_x, ndir_y = -1, 0
    if (event == pygame.K_UP or event == pygame.K_w) and dir_y != 1:
        ndir_x, ndir_y = 0, -1
    if (event == pygame.K_DOWN or event == pygame.K_s) and dir_y != -1:
        ndir_x, ndir_y = 0, 1
def food():
    global food_x, food_y
    run = True

    while run:
        run = False
        food_x = randint(0, WIDTH // snake_size - 1)
        food_y = randint(0, HEIGHT // snake_size - 1)
        for i in range(length + 1):
            if snake_x[i] == food_x and snake_y[i] == food_y:
                run = True
def eat():
    global length, snake_x, snake_y, hscore
    length += 1
    snake_x.append(snake_x[length - 1])
    snake_y.append(snake_y[length - 1])
    if (length+1) > hscore:
        hscore = length + 1
    pygame.display.set_caption(f"{TITLE} ({length + 1}) (High Score: {hscore})")
def slide():
    for i in range(length):
        snake_x[i] = snake_x[i + 1]
        snake_y[i] = snake_y[i + 1]
def die():
    global clock, screen, run

    font = pygame.font.Font(size=112)
    color = (255, 255, 255)
    text_surface = font.render("You Died", True, color)
    text_rect = text_surface.get_rect()
    text_rect.center = (WIDTH // 2, HEIGHT // 2)
    screen.blit(text_surface, text_rect)
    pygame.display.flip()

    run = False

food()

while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            if (length+1) == hscore:
                open(HLOC, "w").write(str(hscore))
            exit(0)
        if event.type == pygame.KEYDOWN:
            key_press(event.key)
        if event.type == pygame.WINDOWFOCUSLOST:
            run = False
        if event.type == pygame.WINDOWFOCUSGAINED:
            run = True
    
    for i in range(length):
        if snake_x[i] == snake_x[length] and snake_y[i] == snake_y[length]:
            die()

    if not run or stop:
        continue
    
    if length > 0:
        slide()
    
    if snake_x[length] == food_x and snake_y[length] == food_y:
        food()
        eat()
    
    dir_x = ndir_x
    dir_y = ndir_y

    snake_x[length] += dir_x
    snake_y[length] += dir_y

    snake_x[length] %= WIDTH // snake_size
    snake_y[length] %= HEIGHT // snake_size

    screen.fill(SCREEN_COLOR)
    
    pygame.draw.circle(screen, RED, (food_x * snake_size + snake_size // 2, food_y * snake_size + snake_size // 2), snake_size // 2)
    for i in range(length + 1):
        pygame.draw.rect(screen, BLUE, pygame.Rect(snake_x[i] * snake_size, snake_y[i] * snake_size, snake_size, snake_size))
    pygame.display.flip()

    clock.tick(speed * 10)