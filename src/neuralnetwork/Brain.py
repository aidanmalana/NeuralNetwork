import math

import numpy as np
import pygame
from pygame.math import Vector2


class Brain:
    def __init__(
        self, n_inputs: int, n_nodes_hl1: int, n_output_nodes: int
    ):
        self.x = np.zeros(n_inputs)
        self.w1 = np.random.rand(n_inputs, n_nodes_hl1) - 0.5
        self.b1 = np.random.rand(n_nodes_hl1) - 0.5
        self.w2 = np.random.rand(n_nodes_hl1, n_output_nodes) - 0.5
        self.b2 = np.random.rand(n_output_nodes) - 0.5
        self.y = np.zeros(n_output_nodes)

    def _activation(self, x: np.ndarray, w: np.ndarray, b: np.ndarray):
        """ReLU"""
        sum = w.dot(x) + b
        return max(0, sum)

    def forward_propagation(
        self,
        x: np.ndarray,
        w1: np.ndarray,
        b1: np.ndarray,
        w2: np.ndarray,
        b2: np.ndarray,
    ):
        a = self._activation(x, w1, b1)
        y = self._activation(a, w2, b2)
        return y

    def one_hot(self, y: np.ndarray):
        self.y_hot = np.zeros(y.size)
        self.y_hot[np.where(y == y.max())] = 1

    def soft_max(self, z: np.ndarray):
        a = np.exp(z) / sum(np.exp(z))
        return a

    def draw(
        self,
        screen: pygame.Surface,
        radius: int,
        len_x: int,
        w1: np.ndarray,
        w2: np.ndarray,
        offset: Vector2,
    ):
        for i in range(len_x):
            pygame.draw.circle(
                screen,
                "white",
                Vector2(2 * radius, 3 * (i + 1) * radius - radius) + offset,
                radius,
                2,
            )

        for i in range(w1.shape[0]):
            for j in range(w1.shape[1]):
                pygame.draw.line(
                    screen,
                    "green" if np.ravel(w1)[i] > 0 else "red",
                    Vector2(3 * radius, 3 * (i + 1) * radius - radius) + offset,
                    Vector2(11 * radius, 3 * (j + 1) * radius - radius),
                    max(0, int( 20 * abs(np.ravel(w1)[i]))),
                )

        for i in range(w1.shape[1]):
            pygame.draw.circle(
                screen,
                "white",
                Vector2(12 * radius, 3 * (i + 1) * radius - radius) + offset,
                radius,
                2,
            )

        for i in range(w2.shape[0]):
            for j in range(w2.shape[1]):
                pygame.draw.line(
                    screen,
                    "green" if np.ravel(w2)[i] > 0 else "red",
                    Vector2(13 * radius, 3 * (i + 1) * radius - radius) + offset,
                    Vector2(21 * radius, 3 * (j + 1) * radius - radius),
                    max(0, int( 20 * abs(np.ravel(w2)[i]))),
                )

        for k in range(w2.shape[1]):
            pygame.draw.circle(
                screen,
                "white",
                Vector2(22 * radius, 3 * (k + 1) * radius - radius) + offset,
                radius,
                2,
            )

