import pygame, random
pygame.init()
WIDTH = 1000
HEIGHT = 700
GRAVITY = 0.2
DT = 1

class Ball:
    def __init__(self, x, y, vx, vy, radius, restitution, colour):
        self.x = x
        self.y = y
        self.vx = vx
        self.vy = vy
        self.radius = radius
        self.restitution = restitution
        self.colour = colour

    def update(self, dt):
        self.vy = self.vy + GRAVITY * dt
        self.y = self.y + self.vy * dt
        self.x += self.vx * dt
    def handle_collisions(self, width ,height):
        if self.y + self.radius >= height:
            self.y = height - self.radius
            self.vy = - self.vy * self.restitution
        elif self.y - self.radius <= 0:
            self.y = self.radius
            self.vy = - self.vy * self.restitution
        if self.x + self.radius >= width:
            self.x = width - self.radius
            self.vx = -self.vx * self.restitution
        elif self.x - self.radius <= 0:
            self.x = self.radius
            self.vx = -self.vx * self.restitution
    def draw(self, screen):
        pygame.draw.circle(screen, self.colour, (self.x, self.y), self.radius)


ball1 = Ball(100, 100, 0, 0, 30, 0.8, (0, 128, 0))
ball2 = Ball(200, 200, 0, 0, 20, 0.6, (255, 0, 0))
ball3 = Ball(300,300,0,0, 40, 0.8, (0, 255, 0))
ball4 = Ball(400,400,0,0, 10, 0.8, (0, 0, 255))
ball5 = Ball(500,500,10,0, 30, 0.8, (0, 255, 255))



balls = [ball1, ball2, ball3, ball4 ,ball5]
SCREEN = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("2D Physics Engine")
clock = pygame.time.Clock()
running = True

while running:

    SCREEN.fill((20, 20, 30))

    for ball in balls:
        ball.update(DT)
        ball.handle_collisions(WIDTH, HEIGHT)
        ball.draw(SCREEN)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.MOUSEBUTTONDOWN:
            pos = event.pos

            radius = random.randint(10, 30)
            vx = random.randint(-5, 5)
            colour = (
                random.randint(0, 255),
                random.randint(0, 255),
                random.randint(0, 255)
            )

            ball = Ball(pos[0], pos[1], vx, 0, radius, 0.8, colour)
            balls.append(ball)
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_c:
                balls = []

    pygame.display.flip()

    clock.tick(60)
pygame.quit()