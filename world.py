from constants import WIDTH, HEIGHT
from ball import Ball
class World:
    def __init__(self, width, height):
        self.width = width
        self.height = height
        self.balls = []
    def add_ball(self, ball):
        self.balls.append(ball)
    def clear(self):
        self.balls.clear()
    def step(self, dt):
        for ball in self.balls:
            ball.update(dt)
            ball.handle_collisions(self.width, self.height)

        for i in range(len(self.balls)):
            for j in range(i + 1, len(self.balls)):
                if self.balls[i].is_colliding(self.balls[j]):
                    self.balls[i].resolve_overlap(self.balls[j])
                    self.balls[i].resolve_velocity(self.balls[j])