import pygame, os
from player import Player
from cursor import Cursor
from proyectiles import Proyectil
from enemigo import Alien

# ------------------ Inicialización ------------------
pygame.mixer.pre_init(44100, -16, 2, 512)
pygame.init()
WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Ruinas de Orión")
clock = pygame.time.Clock()
pygame.mouse.set_visible(False)
BLACK = (0,0,0)
GAME_OVER_FONT = pygame.font.SysFont("comicsansms", 40)

# ------------------ Función para reiniciar el juego ------------------
def reset_game():
    all_sprites = pygame.sprite.Group()
    bullets = pygame.sprite.Group()
    enemigos = pygame.sprite.Group()

    player = Player()
    cursor = Cursor()
    all_sprites.add(player, cursor)

    alien_positions = [(700, 300), (100, 100), (600, 500)]
    for pos in alien_positions:
        alien = Alien(pos)
        all_sprites.add(alien)
        enemigos.add(alien)

    return all_sprites, bullets, enemigos, player, cursor

all_sprites, bullets, enemigos, player, cursor = reset_game()
fondo = pygame.image.load(os.path.join("media", "fondo.png")).convert_alpha()
fondo = pygame.transform.scale(fondo, (WIDTH, HEIGHT))
game_over = False
running = True

# ------------------ Loop principal ------------------
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        # Disparar / Reiniciar
        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            if game_over:
                all_sprites, bullets, enemigos, player, cursor = reset_game()
                game_over = False
            else:
                objetivo = pygame.mouse.get_pos()
                bullet = Proyectil(player.rect.center, objetivo)
                all_sprites.add(bullet)
                bullets.add(bullet)

    if not game_over:
        player.handle_keys()
        player.update()
        cursor.update()
        for alien in enemigos:
            alien.update(player)
        for bullet in bullets:
            bullet.update()

        # Balas vs Aliens
        for bullet in bullets:
            hits = pygame.sprite.spritecollide(bullet, enemigos, False)
            for alien in hits:
                alien.recibir_dano(1)
                bullet.kill()

        # Aliens vs Player: empujar + invencibilidad
        for alien in enemigos:
            dx = player.rect.centerx - alien.rect.centerx
            dy = player.rect.centery - alien.rect.centery
            distancia = (dx**2 + dy**2)**0.5
            if distancia < 50:
                # Empuje
                if distancia != 0:
                    dx /= distancia
                    dy /= distancia
                push_strength = 5
                player.rect.x += int(dx * push_strength)
                player.rect.y += int(dy * push_strength)
                # Daño
                player.take_damage(0.5)
                if player.health <= 0:
                    game_over = True

    # Dibujar fondo
    screen.blit(fondo, (0,0))

    # Dibujar sprites o mensaje de game over
    if game_over:
        text = GAME_OVER_FONT.render("Perdiste, dale click para reiniciar", True, BLACK)
        center_x = (WIDTH // 2) - (text.get_width() // 2)
        center_y = (HEIGHT // 2) - (text.get_height() // 2)
        screen.blit(text, [center_x, center_y])
    else:
        for sprite in all_sprites:
            if isinstance(sprite, Player):
                if sprite.visible:
                    screen.blit(sprite.image, sprite.rect)
            else:
                screen.blit(sprite.image, sprite.rect)

    pygame.display.flip()
    clock.tick(60)

pygame.quit()
