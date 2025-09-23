import pygame
import os

class Cursor(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        self.image = pygame.image.load(os.path.join("media", "puntero.png")).convert()
        self.image.set_colorkey((0, 0, 0))  # Assuming BLACK is (0, 0, 0)
        self.rect = self.image.get_rect()

    def update(self):
        self.rect.center = pygame.mouse.get_pos()