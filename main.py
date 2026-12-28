import pygame
pygame.init()
width = 1000
height = 700
screen = pygame.display.set_mode((width, height))
pygame.display.set_caption("2D Physics Engine")

clock = pygame.time.Clock()
running = True
while running:

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    screen.fill((20, 20, 30))
    pygame.draw.circle(screen, (0, 128, 0), (width // 2, height // 2), 30)
    pygame.display.flip()

    clock.tick(60)
pygame.quit()