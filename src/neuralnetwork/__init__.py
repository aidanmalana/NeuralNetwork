import pygame
from pygame.math import Vector2

from neuralnetwork.Brain import Brain
from neuralnetwork.Pendulum import Pendulum


def main():
    quit = False
    pygame.init()
    screen = pygame.display.set_mode((1280, 720))
    clock = pygame.Clock()

    # Setup neural network
    brain = Brain(4, 3, 2)

    # Setup pendulum
    dt = 0
    gravity = Vector2(0, 20)
    pendulum = Pendulum(Vector2(640, 360), 100)
    vel_const = 500  # Magnitude of horizontal velocity of the pendulum
    n_joints = 2
    for i in range(n_joints):
        pendulum.addJoint(Vector2(640, 360 + 100 * i))

    while not quit:
        for ev in pygame.event.get():
            if ev.type == pygame.QUIT:
                quit = True

        keys = pygame.key.get_pressed()
        if keys[pygame.K_d]:
            x_sign = 1
        elif keys[pygame.K_a]:
            x_sign = -1
        else:
            x_sign = 0

        pendulum.updateJoints(x_sign * vel_const, gravity, dt)
        screen.fill("black")
        pendulum.draw(screen)

        brain.draw(screen, 24, len(brain.x), brain.w1, brain.w2, Vector2(0)) 

        pygame.display.flip()
        dt = clock.tick(60) / 1000

    pygame.quit()
