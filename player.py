import pygame, os

class Player(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        self.image = pygame.image.load(os.path.join("media", "player.png")).convert_alpha()
        self.image = pygame.transform.scale(self.image, (108, 108))
        self.rect = self.image.get_rect()
        self.rect.x = 7
        self.rect.y = 243

        # Velocidades
        self.speed_x = 0
        self.speed_y = 0

        # Vida
        self.max_health = 100
        self.health = self.max_health

        # Invencibilidad
        self.invincible_timer = 0
        self.visible = True  # Para parpadeo

    def handle_keys(self):
        keys = pygame.key.get_pressed()
        self.speed_x = 0
        self.speed_y = 0
        if keys[pygame.K_a]:
            self.speed_x = -5
        if keys[pygame.K_d]:
            self.speed_x = 5
        if keys[pygame.K_w]:
            self.speed_y = -5
        if keys[pygame.K_s]:
            self.speed_y = 5

    def update(self):
        self.rect.x += self.speed_x
        self.rect.y += self.speed_y

        # Limitar al área de pantalla
        if self.rect.x < 0:
            self.rect.x = 0
        if self.rect.x > 800 - self.rect.width:
            self.rect.x = 800 - self.rect.width
        if self.rect.y < 0:
            self.rect.y = 0
        if self.rect.y > 600 - self.rect.height:
            self.rect.y = 600 - self.rect.height

        # Invencibilidad y parpadeo
        if self.invincible_timer > 0:
            self.invincible_timer -= 1/60  # 60 FPS
            self.visible = (int(self.invincible_timer * 20) % 2 == 0)
        else:
            self.visible = True

    def take_damage(self, amount):
        if self.invincible_timer <= 0:
            self.health -= amount
            if self.health <= 0:
                self.health = 0
                print("Jugador murió")
            self.invincible_timer = 0.3  # 0.3 segundos invencible
            print(f"Jugador daño recibido: {amount}, vida actual: {self.health}")