from constants import HEIGHT, WIDTH
import pytest
from ball import Ball
from world import World

def test_mass():
    ball = Ball(0, 0, 0, 0, 20, 1, (255, 0, 0))
    assert ball.mass == 4
def test_collision_detection():
    ball1 = Ball(100, 100, 0, 0, 20, 1, (255, 0, 0))
    ball2 = Ball(110, 100, 0, 0, 30, 1, (255, 0, 0))
    assert ball1.is_colliding(ball2)
def test_no_collision():
    ball1 = Ball(100, 100, 0, 0, 20, 1, (255, 0, 0))
    ball2 = Ball(200, 100, 0, 0, 30, 1, (255, 0, 0))
    assert not ball1.is_colliding(ball2)
def test_gravity():
    ball = Ball(100, 100, 0, 0, 20, 1, (255, 0, 0))
    ball.update(1, 980)
    assert ball.vy == 980
def test_elastic_collision():
    ball1 = Ball(100, 100, 50, 0, 20, 1, (255, 0, 0))
    ball2 = Ball(130, 100, 30, 0, 20, 1, (255, 0, 0))
    ball1.resolve_overlap(ball2)
    ball1.resolve_velocity(ball2)
    assert ball1.vx == 30
    assert ball2.vx == 50
    assert ball1.vy == 0
    assert ball2.vy == 0
def test_resolve_overlap():
    ball1 = Ball(100, 100, 50, 0, 20, 1, (255, 0, 0))
    ball2 = Ball(130, 100, 30, 0, 20, 1, (255, 0, 0))
    ball1.resolve_overlap(ball2)
    distance, unit_x, unit_y = ball1.get_collision_geometry(ball2)
    assert distance == ball1.radius + ball2.radius
def test_weighted_overlap():
    ball1 = Ball(100, 100, 50, 0, 30, 1, (255, 0, 0))
    ball2 = Ball(140, 100, 30, 0, 20, 1, (255, 0, 0))
    initial_x1 = ball1.x
    initial_x2 = ball2.x
    ball1.resolve_overlap(ball2)
    x1 = ball1.x
    x2 = ball2.x
    assert abs(x1 - initial_x1) < abs(x2 - initial_x2)
def test_momentum_conservation():
    ball1 = Ball(100, 100, 50, 0, 25, 1, (255, 0, 0))
    ball2 = Ball(130, 100, 30, 0, 20, 1, (255, 0, 0))
    initial_vx1 = ball1.vx
    initial_vx2 = ball2.vx
    ball1.resolve_velocity(ball2)
    vx1 = ball1.vx
    vx2 = ball2.vx
    assert(ball1.mass*initial_vx1 + ball2.mass*initial_vx2 == pytest.approx(ball1.mass*vx1 + ball2.mass*vx2))
def test_separating_balls():
    ball1 = Ball(100, 100, -50, 0, 20, 1, (255, 0, 0))
    ball2 = Ball(130, 100, 50, 0, 20, 1, (255, 0, 0))
    initial_vx1 = ball1.vx
    initial_vx2 = ball2.vx
    ball1.resolve_velocity(ball2)
    assert(initial_vx1 == ball1.vx)
    assert(initial_vx2 == ball2.vx)
def test_wall_bounce():
    ball = Ball(100, HEIGHT, 0, 50, 20, 1, (255, 0, 0))
    ball.handle_collisions(WIDTH, HEIGHT)
    assert ball.vy < 0
def test_wall_separation():
    ball = Ball(100, HEIGHT, 0, -50, 20, 1, (255, 0, 0))
    ball.handle_collisions(WIDTH, HEIGHT)
    assert ball.y == HEIGHT - ball.radius
    assert ball.vy == -50
def test_resting_ball():
    ball = Ball(100, HEIGHT, 0, 10, 20, 1, (255, 0, 0))
    ball.handle_collisions(WIDTH, HEIGHT)
    assert ball.vy == 0
def test_disabled_gravity():
    ball = Ball(100,100, 50, 0, 20 ,1, (255,0,0))
    ball.update(1, 0)
    assert ball.vy == 0
def test_dragged_ball():
    ball = Ball(100,100,50,0,20,1,(255,0,0))
    ball.is_dragged = True
    ball.update(1,980)
    assert ball.y == 100
    assert ball.vy == 0
def test_dragged_collision():
    ball1 = Ball(100, 100, 0, 0, 20, 1, (255, 0, 0))
    ball1.is_dragged = True
    ball2 = Ball(130, 100, -50, 0, 20, 1, (255, 0, 0))
    ball1.resolve_overlap(ball2)
    ball1.resolve_velocity(ball2)
    assert ball1.vx == 0
    assert ball2.vx == 50
def test_dragged_overlap():
    ball1 = Ball(100, 100, 0, 0, 20, 1, (255, 0, 0))
    ball1.is_dragged = True
    ball2 = Ball(130, 100, -50, 0, 20, 1, (255, 0, 0))
    ball1.resolve_overlap(ball2)
    assert ball1.x == 100
    assert ball2.x == 140
def test_world_clear():
    ball1 = Ball(100, 100, 0, 0, 20, 1, (255, 0, 0))
    ball2 = Ball(130, 100, -50, 0, 20, 1, (255, 0, 0))
    world = World(WIDTH,HEIGHT,980)
    world.balls = [ball1,ball2]
    world.clear()
    assert world.balls == []