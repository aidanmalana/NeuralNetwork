import pygame
from pygame.math import Vector2


class Joint:
    def __init__(self, _pos: Vector2):
        self.pos = _pos.copy()
        self.prev = _pos.copy()
        self.next = Vector2(0)  # Will be set immediately during the physics step
        self.delta = Vector2(0)  # Helpful to keep track of the change in position


class Pendulum:
    def __init__(self, _pos: Vector2, _seperation: int):
        self.pos = _pos.copy()
        self.seperation = _seperation
        self.joints = [Joint(_pos)]
        self.vel: float = 0
        self.accel = 0

    def addJoint(self, pos: Vector2):
        self.joints.append(Joint(pos))

    def updateJoints(self, x_move: float, gravity: Vector2, dt: float):
        # Anchor
        anchor = self.joints[0]
        anchor.prev.y = 360
        anchor.pos.y = 360
        anchor.prev.x = anchor.pos.x
        anchor.pos.x += x_move * dt
        anchor.delta = anchor.pos - anchor.prev

        # Apply gravity
        for j in self.joints[1:]:
            j.next = 2 * j.pos - j.prev + gravity * dt**2
            j.prev = j.pos.copy()
            j.pos = j.next.copy()

        # Apply constraints
        for i in range(1, len(self.joints)):
            parent = self.joints[i - 1]
            child = self.joints[i]

            offset = child.pos - parent.pos
            distance = offset.length()
            if distance == 0:
                continue

            direction = offset / distance

            child.pos = parent.pos + direction * self.seperation

            child.delta = child.pos - child.prev

            relative_displacement = child.delta - parent.delta
            relative_displacement -= direction * relative_displacement.dot(direction)

            child.prev = child.pos - (parent.delta + relative_displacement)

    def draw(self, screen):
        pygame.draw.circle(screen, "white", self.joints[0].pos, 10)
        for i in range(1, len(self.joints)):
            pygame.draw.circle(screen, "white", self.joints[i].pos, 10)
            pygame.draw.line(
                screen, "white", self.joints[i - 1].pos, self.joints[i].pos, 2
            )
