import pygame
pygame.init()
width = 1000
height = 700
x = width//2
vx = 2
y = height//2
vy = 2
RADIUS = 30

screen = pygame.display.set_mode((width, height))
pygame.display.set_caption("2D Physics Engine")


clock = pygame.time.Clock()
running = True

while running:

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    screen.fill((20, 20, 30))
    x += vx
    if x + RADIUS >= width or  x - RADIUS <= 0:
        vx = -vx
    y += vy
    if y + RADIUS >= height or y - RADIUS <= 0:
        vy = -vy
    pygame.draw.circle(screen, (0, 128, 0), (x, y), RADIUS)
    pygame.display.flip()

    clock.tick(60)
pygame.quit()