import pygame
import sys

# Initialize pygame
pygame.init()

# Set up display
WIDTH, HEIGHT = 640, 480
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Sample Game")

# Set up colors
WHITE = (255, 255, 255)
RED = (255, 0, 0)

# Set up player
player_pos = [WIDTH // 2, HEIGHT // 2]
player_size = 50
player_speed = 5

clock = pygame.time.Clock()

# Game loop
running = True
while running:
    screen.fill(WHITE)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # Key handling
    keys = pygame.key.get_pressed()
    if keys[pygame.K_LEFT]:
        player_pos[0] -= player_speed
    if keys[pygame.K_RIGHT]:
        player_pos[0] += player_speed
    if keys[pygame.K_UP]:
        player_pos[1] -= player_speed
    if keys[pygame.K_DOWN]:
        player_pos[1] += player_speed

    # Draw player
    pygame.draw.rect(screen, RED, (*player_pos, player_size, player_size))

    pygame.display.flip()
    clock.tick(60)

pygame.quit()
sys.exit()