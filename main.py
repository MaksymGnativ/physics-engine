import pygame, random
pygame.init()
from constants import *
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

selected_ball = None
offset_x = 0
offset_y = 0
mouse_x = None
mouse_y = None


while running:
    frame_dt = clock.tick(FPS) / 1000
    accumulator += frame_dt
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            selected_ball = None
            mouse_x, mouse_y = event.pos
            for ball in world.balls:
                if ball.contains_point(mouse_x,mouse_y):
                    selected_ball = ball
                    ball.is_dragged = True
                    offset_x = selected_ball.x - mouse_x
                    offset_y = selected_ball.y - mouse_y
                    break
            if selected_ball is None:
                radius = random.randint(10, 30)
                vx = random.randint(-300, 300)
                colour = (
                    random.randint(0, 255),
                    random.randint(0, 255),
                    random.randint(0, 255)
                )

                ball = Ball(mouse_x, mouse_y, vx, 0, radius, 0.8, colour)
                world.add_ball(ball)

        if event.type == pygame.MOUSEBUTTONUP and event.button == 1:
            if selected_ball is not None:
                selected_ball.is_dragged = False
                if frame_dt != 0:
                    selected_ball.vx = (pygame.mouse.get_pos()[0] - mouse_x) / frame_dt * MOUSE_VELOCITY_MULTIPLIER
                    selected_ball.vy = (pygame.mouse.get_pos()[1] - mouse_y) / frame_dt * MOUSE_VELOCITY_MULTIPLIER
                selected_ball = None

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_c:
                world.clear()
                if selected_ball is not None:
                    selected_ball.is_dragged = False
                    selected_ball = None
    if mouse_x is not None and mouse_y is not None and selected_ball is not None and frame_dt != 0:
        selected_ball.vx = (pygame.mouse.get_pos()[0] - mouse_x)/frame_dt * MOUSE_VELOCITY_MULTIPLIER
        selected_ball.vy = (pygame.mouse.get_pos()[1] - mouse_y)/frame_dt * MOUSE_VELOCITY_MULTIPLIER

    if selected_ball is not None:
        mouse_x, mouse_y = pygame.mouse.get_pos()
        selected_ball.x = mouse_x + offset_x
        selected_ball.y = mouse_y + offset_y

    while accumulator >= PHYSICS_DT:
        world.step(PHYSICS_DT)
        accumulator -= PHYSICS_DT

    SCREEN.fill((20, 20, 30))
    for ball in world.balls:
        ball.draw(SCREEN)
    pygame.display.flip()
pygame.quit()