import pygame
pygame.init()
width = 1000
height = 700
RADIUS = 30
GRAVITY = 0.2
RESTITUTION = 0.8
x = width//2
y = 3 * RADIUS
vy = 0
dt = 1

screen = pygame.display.set_mode((width, height))
pygame.display.set_caption("2D Physics Engine")


clock = pygame.time.Clock()
running = True

while running:

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    screen.fill((20, 20, 30))
    vy = vy + GRAVITY*dt
    y = y + vy*dt
    if y + RADIUS >= height:
        y = height - RADIUS
        vy = -vy * RESTITUTION
    pygame.draw.circle(screen, (0, 128, 0), (x, y), RADIUS)
    pygame.display.flip()

    clock.tick(60)
pygame.quit()