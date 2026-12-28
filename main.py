import pygame
pygame.init()
screen = pygame.display.set_mode((1000, 700))
pygame.display.set_caption("2D Physics Engine")

clock = pygame.time.Clock()
running = True
while running:

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    screen.fill((20, 20, 30))
    pygame.display.flip()

    clock.tick(60)
pygame.quit()