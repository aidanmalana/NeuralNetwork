import pygame

def main():
    quit = False
    pygame.init()
    screen = pygame.display.set_mode((1280, 720))
    clock = pygame.Clock()

    while not quit:
        for ev in pygame.event.get():
            if ev.type == pygame.QUIT:
                quit = True

        screen.fill('black')

        pygame.display.flip()
        _ = clock.tick(60)

    pygame.quit()

