import pygame, random
pygame.init()
from constants import WIDTH, HEIGHT, PHYSICS_DT
from ball import Ball
from world import World
accumulator = 0
SCREEN = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("2D Physics Engine")
world = World(WIDTH, HEIGHT)

ball1 = Ball(100, 100, 0, 0, 30, 0.8, (0, 128, 0))
ball2 = Ball(200, 200, 0, 0, 20, 0.6, (255, 0, 0))
ball3 = Ball(300,300,0,0, 40, 0.8, (0, 255, 0))
ball4 = Ball(400,400,0,0, 10, 0.8, (0, 0, 255))
ball5 = Ball(500,500,0,0, 30, 0.8, (0, 255, 255))

balls = [ball1, ball2, ball3, ball4 ,ball5]
for ball in balls:
    world.add_ball(ball)
clock = pygame.time.Clock()
running = True


while running:
    accumulator += clock.tick(144)/1000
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
            world.add_ball(ball)
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_c:
                world.clear()

    while accumulator >= PHYSICS_DT:
        world.step(PHYSICS_DT)
        accumulator -= PHYSICS_DT

    SCREEN.fill((20, 20, 30))
    for ball in world.balls:
        ball.draw(SCREEN)
    pygame.display.flip()
pygame.quit()