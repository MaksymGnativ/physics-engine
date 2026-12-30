from constants import GRAVITY, BOUNCE_THRESHOLD
import pygame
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
        self.is_dragged = False

    def update(self, dt):
        if not self.is_dragged:
            self.vy = self.vy + GRAVITY * dt
            self.y = self.y + self.vy * dt
            self.x += self.vx * dt
        elif self.is_dragged:
            return
    def handle_collisions(self, width ,height):
        if self.y + self.radius >= height:
            self.y = height - self.radius
            if self.vy >= BOUNCE_THRESHOLD:
                self.vy = - self.vy * self.restitution
            elif 0 < self.vy < BOUNCE_THRESHOLD:
                self.vy = 0
        elif self.y - self.radius <= 0:
            self.y = self.radius
            if self.vy < 0:
                self.vy = - self.vy * self.restitution
        if self.x + self.radius >= width:
            self.x = width - self.radius
            if self.vx > 0:
                self.vx = -self.vx * self.restitution
        elif self.x - self.radius <= 0:
            self.x = self.radius
            if self.vx < 0:
                self.vx = -self.vx * self.restitution

    def draw(self, screen):
        pygame.draw.circle(screen, self.colour, (self.x, self.y), self.radius)
    def is_colliding(self, other):
        distance_squared = (self.x-other.x)**2 + (self.y - other.y)**2
        radius_sum = self.radius + other.radius
        return distance_squared <= radius_sum**2
    def get_collision_geometry(self, other):
        dx = self.x - other.x
        dy = self.y - other.y
        distance = (dx ** 2 + dy ** 2) ** 0.5
        if distance == 0:
            unit_x = 1
            unit_y = 0
        else:
            unit_x = dx / distance
            unit_y = dy / distance
        return distance, unit_x, unit_y
    def resolve_overlap(self, other):
        distance, unit_x, unit_y = self.get_collision_geometry(other)
        radius_sum = self.radius + other.radius
        deep = radius_sum - distance
        k = self.mass/other.mass
        if not self.is_dragged and not other.is_dragged:
            self.x += deep * unit_x / (k + 1)
            self.y += deep * unit_y / (k + 1)
            other.x -= deep * unit_x * k / (k + 1)
            other.y -= deep * unit_y * k / (k + 1)
        elif self.is_dragged:
            other.x -= deep*unit_x
            other.y -= deep*unit_y
        elif other.is_dragged:
            self.x += deep * unit_x
            self.y += deep * unit_y

    def resolve_velocity(self,other):
        distance, unit_x, unit_y = self.get_collision_geometry(other)
        rvx = self.vx - other.vx
        rvy = self.vy - other.vy
        vn = rvx*unit_x + rvy*unit_y
        if vn >= 0:
            return
        if not self.is_dragged and not other.is_dragged:
            I = -((1 + min(self.restitution, other.restitution)) * vn) / ((1 / self.mass) + (1 / other.mass))
            self.vx += I * unit_x / self.mass
            self.vy += I * unit_y / self.mass
            other.vx -= I * unit_x / other.mass
            other.vy -= I * unit_y / other.mass
        elif self.is_dragged:
            I = -((1 + min(self.restitution, other.restitution)) * vn) / (1 / other.mass)
            other.vx -= I * unit_x / other.mass
            other.vy -= I * unit_y / other.mass
        elif other.is_dragged:
            I = -((1 + min(self.restitution, other.restitution)) * vn) / (1 / self.mass)
            self.vx += I * unit_x / self.mass
            self.vy += I * unit_y / self.mass

    def contains_point(self, x ,y):
        distance_squared = (self.x-x)**2 + (self.y-y)**2
        return distance_squared <= self.radius**2