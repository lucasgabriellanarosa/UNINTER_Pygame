import pygame
import os
from src.settings import *
from src.menu import menu_selection, draw_text
from src.player import Player
from src.coin import Coin
from src.obstacle import Obstacle
from src.tile import Tile
from src.camera import Camera
from src.background import Background
from src.wall import Wall
from src.utils import resource_path

pygame.init()
pygame.mixer.init()
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption(TITLE)
clock = pygame.time.Clock()

# Assets
coin_sound = pygame.mixer.Sound(resource_path(os.path.join('assets', 'sounds', 'sfx_coin.ogg')))
hurt_sound = pygame.mixer.Sound(resource_path(os.path.join('assets', 'sounds', 'fah.mp3')))
win_sound = pygame.mixer.Sound(resource_path(os.path.join('assets', 'sounds', 'yay.mp3')))
game_over_sound = pygame.mixer.Sound(resource_path(os.path.join('assets', 'sounds', 'spongebob.mp3')))
heart_img = pygame.transform.scale(pygame.image.load(resource_path(os.path.join('assets', 'ui', 'heart.png'))).convert_alpha(), (30, 30))

# Cria o mapa 
def setup_level(all_sprites, coins, obstacles):
    tiles = pygame.sprite.Group()
    invisible_walls = pygame.sprite.Group()

    for row_index, row in enumerate(LEVEL_MAP):
        for col_index, cell in enumerate(row):
            x, y = col_index * 50, row_index * 50
            
            # Plataformas
            if cell in ['D', 'E', 'F', 'I', 'G', 'H', 'L', 'J', 'K']:
                tile = Tile(x, y, cell)
                tiles.add(tile)
                all_sprites.add(tile)
                
            # Moedas
            elif cell == 'C':
                coin = Coin(x, y - 10)
                coins.add(coin)
                all_sprites.add(coin)
                
            # Inimigos
            elif cell in ['A', 'B']:
                type = 'mouse' if cell == 'A' else 'slime'
                enemy = Obstacle(x, y, type)
                obstacles.add(enemy)
                all_sprites.add(enemy)
                
            # Paredes invisíveis
            elif cell == 'W':
                wall = Wall(x, y, 50, 50)
                invisible_walls.add(wall)

    return tiles, invisible_walls 

# Tela de vitória ou derrota
def final_screen(text, cor):
    while True:
        screen.fill(BLACK)
        draw_text(screen, text, 60, SCREEN_WIDTH//2, 200, cor)
        draw_text(screen, "ENTER para Reiniciar | ESC para Sair", 30, SCREEN_WIDTH//2, 400, WHITE)
        pygame.display.flip()
        for event in pygame.event.get():
            if event.type == pygame.QUIT: return "SAIR"
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_RETURN or event.key == pygame.K_KP_ENTER: return "REINICIAR"
                if event.key == pygame.K_ESCAPE: return "SAIR"

# Inicia Jogo
def run_game():
    # Escolhe Personagem
    chosen_char = menu_selection(screen)
    if not chosen_char: return "SAIR"

    pygame.mixer.music.load(resource_path(os.path.join('assets', 'sounds', 'soundtracks', 'journey.wav')))
    pygame.mixer.music.play(-1)
    
    all_sprites, coins, obstacles = pygame.sprite.Group(), pygame.sprite.Group(), pygame.sprite.Group()
    player = Player(chosen_char)

    all_sprites.add(player)

    level_tiles, invisible_walls = setup_level(all_sprites, coins, obstacles)

    total_moedas, coletadas = len(coins), 0
    
    camera, bg, font = Camera(SCREEN_WIDTH, SCREEN_HEIGHT), Background(), pygame.font.SysFont(None, 48)

    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT: return "SAIR"
        
        if player.rect.top > SCREEN_HEIGHT: player.vidas = 0
        
        # Update Functions
        coins.update()
        obstacles.update(invisible_walls)
        player.update(level_tiles)
        camera.update(player)

        # Colisões do player
        if pygame.sprite.spritecollide(player, coins, True):
            coin_sound.play(); coletadas += 1
        if pygame.sprite.spritecollide(player, obstacles, False) and not player.invulnerable:
            hurt_sound.play(); player.hurt()

        # Desenha fundo
        bg.draw(screen, camera.camera.x)
        for sprite in all_sprites: screen.blit(sprite.image, camera.apply(sprite))
        
        # Informações da tela
        screen.blit(font.render(f"Moedas: {coletadas}/{total_moedas}", True, ORANGE), (20, 20))
        for i in range(player.vidas): screen.blit(heart_img, (20 + (i * 40), 60))

        # Condições de vitória ou derrota
        if player.vidas <= 0:
            game_over_sound.play()
            return final_screen("GAME OVER", "RED")
        if coletadas == total_moedas:
            win_sound.play()
            return final_screen("VOCÊ VENCEU!", "GREEN")

        pygame.display.flip()
        clock.tick(FPS)

if __name__ == "__main__":
    while True:
        if run_game() == "SAIR": break
    pygame.quit()