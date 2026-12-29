import pygame, random
pygame.init()
WIDTH = 1000
HEIGHT = 700
GRAVITY = 980
dt = 0

class Ball:
    def __init__(self, x, y, vx, vy, radius, restitution, colour):
        self.x = x
        self.y = y
        self.vx = vx
        self.vy = vy
        self.radius = radius
        self.restitution = restitution
        self.colour = colour
        self.mass = self.radius**2 / 100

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
    def is_colliding(self, other):
        distance_squared = (self.x-other.x)**2 + (self.y - other.y)**2
        radius_sum = self.radius + other.radius
        return distance_squared <= radius_sum**2
    def resolve_overlap(self, other):
        dx = self.x - other.x
        dy = self.y - other.y
        distance = (dx ** 2 + dy ** 2)**0.5
        if distance == 0:
            unit_x = 1
            unit_y = 0
        else:
            unit_x = dx / distance
            unit_y = dy / distance
        radius_sum = self.radius + other.radius
        deep = radius_sum - distance
        k = self.mass/other.mass
        self.x += deep*unit_x/(k+1)
        self.y += deep*unit_y/(k+1)
        other.x -= deep*unit_x*k/(k+1)
        other.y -= deep*unit_y*k/(k+1)
    def resolve_velocity(self,other):
        dx = self.x - other.x
        dy = self.y - other.y
        distance = (dx ** 2 + dy ** 2) ** 0.5
        if distance == 0:
            unit_x = 1
            unit_y = 0
        else:
            unit_x = dx / distance
            unit_y = dy / distance
        rvx = self.vx - other.vx
        rvy = self.vy - other.vy
        vn = rvx*unit_x + rvy*unit_y
        if vn >= 0:
            return

        I = -((1 + min(self.restitution, other.restitution)) * vn)/((1/self.mass) + (1/other.mass))
        self.vx += I*unit_x/self.mass
        self.vy += I*unit_y/self.mass
        other.vx -= I*unit_x/other.mass
        other.vy -= I*unit_y/other.mass

ball1 = Ball(100, 100, 0, 0, 30, 0.8, (0, 128, 0))
ball2 = Ball(200, 200, 0, 0, 20, 0.6, (255, 0, 0))
ball3 = Ball(300,300,0,0, 40, 0.8, (0, 255, 0))
ball4 = Ball(400,400,0,0, 10, 0.8, (0, 0, 255))
ball5 = Ball(500,500,0,0, 30, 0.8, (0, 255, 255))

balls = [ball1, ball2, ball3, ball4 ,ball5]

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