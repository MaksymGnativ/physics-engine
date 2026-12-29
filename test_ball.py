from ball import Ball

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
    ball.update(1)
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