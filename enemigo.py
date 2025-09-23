import pygame
import os
import math

class Alien(pygame.sprite.Sprite):
    def __init__(self, posicion):
        super().__init__()
        self.image = pygame.image.load(os.path.join("media", "alien.png")).convert_alpha()
        self.image = pygame.transform.scale(self.image, (40, 40))
        self.rect = self.image.get_rect(center=posicion)

        self.velocidad = 2
        self.hp = 5  # vida del alien más pequeño

    def update(self, player):
        # seguir al jugador
        dx = player.rect.centerx - self.rect.centerx
        dy = player.rect.centery - self.rect.centery
        distancia = math.hypot(dx, dy)
        if distancia != 0:
            dx, dy = dx / distancia, dy / distancia
        self.rect.x += dx * self.velocidad
        self.rect.y += dy * self.velocidad

    def recibir_dano(self, cantidad):
        self.hp -= cantidad
        if self.hp <= 0:
            self.kill()
