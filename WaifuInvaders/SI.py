import random
import pygame
import sys

pygame.init()
pygame.font.init()
pygame.mixer.init()

SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600
PLAYER_SPEED = 5
BULLET_SPEED = 7

WHITE = (255, 255, 255)
BLACK = (0, 0, 0)

screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
clock = pygame.time.Clock()
font = pygame.font.SysFont("Arial", 30)

shoot_sound = pygame.mixer.Sound("shoot.wav")
pygame.mixer.music.load("background.mp3")
pygame.mixer.music.play(-1)

player_img = pygame.image.load("player.png")
player_img = pygame.transform.scale(player_img, (50, 40))

enemy_img = pygame.image.load("enemy.png")
enemy_img = pygame.transform.scale(enemy_img, (50, 50))

player = pygame.Rect(375, 550, 50, 40)
bullets = []
enemies = []
points = 0

for i in range(5):
    enemies.append(pygame.Rect(random.randint(0, SCREEN_WIDTH - 50), random.randint(0, 200), 50, 50))

enemy_direction = 2

while True:
    screen.fill(BLACK)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit();
            sys.exit()
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE:
                bullets.append(pygame.Rect(player.centerx - 2, player.top, 5, 10))
                shoot_sound.play()

    keys = pygame.key.get_pressed()
    if keys[pygame.K_LEFT] and player.left > 0: player.x -= PLAYER_SPEED
    if keys[pygame.K_RIGHT] and player.right < SCREEN_WIDTH: player.x += PLAYER_SPEED

    for enemy in enemies:
        enemy.x += enemy_direction

    if any(enemy.right >= SCREEN_WIDTH for enemy in enemies) or any(enemy.left <= 0 for enemy in enemies):
        enemy_direction *= -1

    for bullet in bullets[:]:
        bullet.y -= BULLET_SPEED
        if bullet.bottom < 0:
            bullets.remove(bullet)
            continue

        for enemy in enemies[:]:
            if bullet.colliderect(enemy):
                enemies.remove(enemy)
                bullets.remove(bullet)
                points += 10
                new_enemy = pygame.Rect(random.randint(0, SCREEN_WIDTH - 50), 0, 50, 50)
                enemies.append(new_enemy)
                break
    screen.blit(player_img, player.topleft)
    
    for bullet in bullets:
        pygame.draw.rect(screen, WHITE, bullet)
        
    for enemy in enemies:
        screen.blit(enemy_img, enemy.topleft)

    score_text = font.render(f"Points: {points}", True, WHITE)
    screen.blit(score_text, (650, 10))

    pygame.display.flip()
    clock.tick(60)