import pygame
import os
import math

class Proyectil(pygame.sprite.Sprite):
    disparo_sonido = None

    def __init__(self, posicion, objetivo):
        super().__init__()
        self.image = pygame.image.load(os.path.join("media", "proyectil.png")).convert_alpha()
        self.image = pygame.transform.scale(self.image, (64, 64))
        self.rect = self.image.get_rect(center=posicion)

        # Guardar posición real en floats
        self.x = float(posicion[0])
        self.y = float(posicion[1])

        # Vector dirección hacia el mouse
        dx = objetivo[0] - posicion[0]
        dy = objetivo[1] - posicion[1]
        distancia = math.hypot(dx, dy)
        if distancia == 0:
            distancia = 1
        self.vel_x = dx / distancia * 10
        self.vel_y = dy / distancia * 10

        # Cargar y reproducir sonido
        if Proyectil.disparo_sonido is None:
            Proyectil.disparo_sonido = pygame.mixer.Sound(os.path.join("sounds", "gun-shot.wav"))
        Proyectil.disparo_sonido.play()

    def update(self):
        # Actualizar posición real
        self.x += self.vel_x
        self.y += self.vel_y

        # Sincronizar con el rect (int)
        self.rect.center = (int(self.x), int(self.y))

        # Eliminar si sale de pantalla
        if (self.rect.right < 0 or self.rect.left > 800 or
            self.rect.bottom < 0 or self.rect.top > 600):
            self.kill()
