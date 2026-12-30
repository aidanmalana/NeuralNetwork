import pygame
from pygame.math import Vector2


class Joint:
    def __init__(self, _pos: Vector2):
        self.pos = _pos
        self.prev = _pos
        self.next = Vector2(0) # Will be set immediately in the update function


class Pendulum:
    def __init__(self, _pos: Vector2, _seperation: int):
        self.pos = _pos
        self.seperation = _seperation
        self.joints = [Joint(_pos)]

    def addJoint(self, pos: Vector2):
        self.joints.append(Joint(pos))

    def updateJoints(self, dt: float):
        self.joints[0].pos = Vector2(pygame.mouse.get_pos())
        # Apply gravity
        for j in self.joints[1:]:
            j.next = j.pos + 0.99 * (j.pos - j.prev) + 0.5 * Vector2(0, 100) * dt**2
            j.prev = j.pos
            j.pos = j.next

        # Apply constraints
        for i in range(1, len(self.joints)):
            delta = self.joints[i].pos.distance_to(self.joints[i - 1].pos)
            if delta != self.seperation and delta != 0:
                self.joints[i].pos.update(
                    self.joints[i - 1].pos
                    + (self.joints[i].pos - self.joints[i - 1].pos).normalize()
                    * self.seperation
                )

    def draw(self, screen):
        pygame.draw.circle(screen, "white", self.joints[0].pos, 10)
        for i in range(1, len(self.joints)):
            pygame.draw.circle(screen, "white", self.joints[i].pos, 10)
            pygame.draw.line(
                screen, "white", self.joints[i - 1].pos, self.joints[i].pos, 2
            )
