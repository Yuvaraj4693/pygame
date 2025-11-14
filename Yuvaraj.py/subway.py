import pygame

pygame.init()

GROUND_HEIGHT = 100
FPS = 60
WHITE = (255, 255, 255)

# FULLSCREEN
screen = pygame.display.set_mode((0, 0), pygame.FULLSCREEN)
WIDTH, HEIGHT = screen.get_size()

player_img = pygame.image.load('player.png')
player_img = pygame.transform.scale(player_imcg, (160, 160))

# LOAD 6 DIFFERENT OBSTACLES
obstacle_imgs = [
    pygame.transform.scale(pygame.image.load('obstacle1.png'), (80, 80)),
    pygame.transform.scale(pygame.image.load('obstacle2.png'), (80, 80)),
    pygame.transform.scale(pygame.image.load('obstacle3.png'), (80, 80)),
    pygame.transform.scale(pygame.image.load('obstacle4.png'), (80, 80)),
    pygame.transform.scale(pygame.image.load('obstacle5.png'), (80, 80)),
    pygame.transform.scale(pygame.image.load('obstacle6.png'), (80, 80))
]

# PLAYER VARIABLES
player_x = WIDTH // 2
player_y = HEIGHT - GROUND_HEIGHT - player_img.get_height()
player_speed = 5
player_jump = False
jump_velocity = 30
gravity = 1
velocity_y = 0

# SETUP 6 OBSTACLES
obstacle_speed = 6
obstacles = []

GAP = 1000
for i in range(6):
    img = obstacle_imgs[i]
    x = WIDTH + (i * GAP)
    y = HEIGHT - GROUND_HEIGHT - img.get_height()
    obstacles.append([x, y, img])

score = 0

clock = pygame.time.Clock()
running = True

while running:
    clock.tick(FPS)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    keys = pygame.key.get_pressed()
    if keys[pygame.K_ESCAPE]:
        running = False

    if keys[pygame.K_LEFT]:
        player_x -= player_speed
    if keys[pygame.K_RIGHT]:
        player_x += player_speed
    if keys[pygame.K_SPACE] and not player_jump:
        player_jump = True
        velocity_y = -jump_velocity

    if player_jump:
        player_y += velocity_y
        velocity_y += gravity
        if player_y >= HEIGHT - GROUND_HEIGHT - player_img.get_height():
            player_y = HEIGHT - GROUND_HEIGHT - player_img.get_height()
            player_jump = False

    # MOVE ALL OBSTACLES
    for obs in obstacles:
        obs[0] -= obstacle_speed

    # RESET OBSTACLES + SCORE
    for obs in obstacles:
        if obs[0] < -obs[2].get_width():
            obs[0] = WIDTH + 200
            score += 1

    # COLLISION CHECK
    player_rect = pygame.Rect(player_x, player_y, player_img.get_width(), player_img.get_height())

    for obs in obstacles:
        img = obs[2]
        obstacle_rect = pygame.Rect(obs[0], obs[1], img.get_width(), img.get_height())
        if player_rect.colliderect(obstacle_rect):
            running = False

    # DRAW
    screen.fill(WHITE)
    screen.blit(player_img, (player_x, player_y))

    for obs in obstacles:
        screen.blit(obs[2], (obs[0], obs[1]))

    score_text = pygame.font.Font(None, 36).render(f"Score: {score}", True, (0,0,0))
    screen.blit(score_text, (20, 20))

    pygame.display.flip()

# GAME OVER
screen.fill(WHITE)
font = pygame.font.Font(None, 72)
screen.blit(font.render("Game Over!", True, (255, 0, 0)), (WIDTH//2 - 200, HEIGHT//2 - 80))

pygame.display.flip()
pygame.time.delay(2000)

pygame.quit()


