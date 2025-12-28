import pygame
from player import Player
from Enemy import Enemy

pygame.init()
screen = pygame.display.set_mode((640, 480))
clock = pygame.time.Clock()

player = Player(320, 240)
enemy = Enemy(100, 100)

running = True
while running:
    dt = clock.tick(60) / 1000

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_LEFT: player.left_pressed = True
            if event.key == pygame.K_RIGHT: player.right_pressed = True
            if event.key == pygame.K_UP: player.up_pressed = True
            if event.key == pygame.K_DOWN: player.down_pressed = True

        if event.type == pygame.KEYUP:
            if event.key == pygame.K_LEFT: player.left_pressed = False
            if event.key == pygame.K_RIGHT: player.right_pressed = False
            if event.key == pygame.K_UP: player.up_pressed = False
            if event.key == pygame.K_DOWN: player.down_pressed = False

    player.update(dt)
    enemy.update(dt, player)

    screen.fill((30, 30, 30))
    screen.blit(player.image, player.rect)
    screen.blit(enemy.image, enemy.rect)
    pygame.display.flip()

pygame.quit()
