import pygame, random
pygame.init()
from constants import WIDTH, HEIGHT, GRAVITY, dt
from test_ball import balls
from ball import Ball

SCREEN = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("2D Physics Engine")

clock = pygame.time.Clock()
running = True

while running:

    SCREEN.fill((20, 20, 30))

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.MOUSEBUTTONDOWN:
            pos = event.pos

            radius = random.randint(10, 30)
            vx = random.randint(-300, 300)
            colour = (
                random.randint(0, 255),
                random.randint(0, 255),
                random.randint(0, 255)
            )

            ball = Ball(pos[0], pos[1], vx, 0, radius, 0.8, colour)
            balls.append(ball)
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_c:
                balls.clear()

    for ball in balls:
        ball.update(dt)
        ball.handle_collisions(WIDTH, HEIGHT)

    for i in range(len(balls)):
        for j in range(i + 1, len(balls)):
            if balls[i].is_colliding(balls[j]):
                balls[i].resolve_overlap(balls[j])
                balls[i].resolve_velocity(balls[j])
    for ball in balls:
        ball.draw(SCREEN)
    pygame.display.flip()

    dt = clock.tick(144)/1000
pygame.quit()