import pygame
from pygame.math import Vector2

from neuralnetwork.Pendulum import Pendulum


def main():
    quit = False
    pygame.init()
    screen = pygame.display.set_mode((1280, 720))
    clock = pygame.Clock()
    dt = 0
    pendulum = Pendulum(Vector2(pygame.mouse.get_pos()), 50)
    pendulum.addJoint(Vector2(0))
    pendulum.addJoint(Vector2(0))

    while not quit:
        for ev in pygame.event.get():
            if ev.type == pygame.QUIT:
                quit = True

        pendulum.updateJoints(dt)
        screen.fill("black")
        pendulum.draw(screen)

        pygame.display.flip()
        dt = clock.tick(60) / 1000

    pygame.quit()
