import pygame
import numpy as np

class Brain:
    def __init__(self, n_inputs: int, n_nodes_hl1: int, n_nodes_hl2: int, n_output_nodes: int):
        self.x = np.zeros(n_inputs)
        self.w1 = np.random.rand(n_inputs, n_nodes_hl1) - 0.5
        self.b1 = np.random.rand(n_inputs, n_nodes_hl1) - 0.5
        self.a1 = np.zeros(n_nodes_hl1)
        self.w2 = np.random.rand(n_nodes_hl1, n_nodes_hl2) - 0.5
        self.b2 = np.random.rand(n_nodes_hl1, n_nodes_hl2) - 0.5
        self.y_max = np.zeros(n_output_nodes)
        self.y_hot = np.zeros(n_output_nodes)

    def activation(self, x, w, b):
        # return a
        pass

    def forward_propagation(self):
        pass

    def one_hot(self):
        pass

    def soft_max(self):
        pass

    def calculate_loss(self):
        pass

    def back_propagation(self):
        pass

    def draw(self):
        pass
