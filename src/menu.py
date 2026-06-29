import pygame
import os
from src.settings import *
from src.utils import resource_path

pygame.mixer.init()

try:
    menu_mov = pygame.mixer.Sound(resource_path(os.path.join('assets', 'sounds', 'sfx_select.ogg')))
    menu_select = pygame.mixer.Sound(resource_path(os.path.join('assets', 'sounds', 'sfx_gem.ogg')))

except FileNotFoundError:
    print("Aviso: Arquivo de música de fundo não encontrado.")

# Função de gerar painel onde fica a imagem do personagem
def draw_panel(screen, x, y, width, height):
    pygame.draw.rect(screen, (249, 236, 229), (x, y, width, height), border_radius=15)
    pygame.draw.rect(screen, BLACK, (x, y, width, height), 3, border_radius=15)

# Gera textos
def draw_text(screen, text, size, x, y, color=WHITE):
    font = pygame.font.Font(FONT_NAME, size)
    text_surface = font.render(text, True, color)
    text_rect = text_surface.get_rect(center=(x, y))
    screen.blit(text_surface, text_rect)

# Gera menu inicial
def menu_selection(screen):

    pygame.mixer.music.load(resource_path(os.path.join('assets', 'sounds', 'soundtracks', 'start.wav')))
    pygame.mixer.music.set_volume(0.3)
    pygame.mixer.music.play(-1)

    selected_index = 0
    running = True
    
    while running:

        screen.fill(BLUE)
        
        char_name = CHARACTERS[selected_index]
        char_data = CHARACTERS_DATA[char_name]
        
        # 1. Desenha Título
        draw_text(screen, "ESCOLHA SEU PERSONAGEM", 50, SCREEN_WIDTH//2, 80, ORANGE)
        
        # 2. Desenha a lista de personagens
        for i, name in enumerate(CHARACTERS):
            color = ORANGE if i == selected_index else WHITE
            draw_text(screen, name, 30, SCREEN_WIDTH//2 + 50 , 250 + i*60, color)
        
        # 3. Desenha a imagem do personagem selecionado
        panel_w = 250
        panel_h = 300
        panel_x = (SCREEN_WIDTH // 2 - 275)
        panel_y = 200
    
        # Painel do personagem
        draw_panel(screen, panel_x, panel_y, panel_w, panel_h)
        
        img_path = resource_path(os.path.join('assets', 'characters', char_data['color'], char_data['img']))
        if os.path.exists(img_path):
            char_img = pygame.image.load(img_path).convert_alpha()
            char_img = pygame.transform.scale(char_img, (150, 150))
            screen.blit(char_img, (panel_x + 50, panel_y + 25))
        
        # 4. Desenha a legenda da habilidade
        draw_text(screen, char_data['habilidade'], 25, panel_x + 125, panel_y + 225, BLACK)
        
        # 5. Guia de controles         
        draw_text(screen, "CONTROLES DO JOGO", 30, SCREEN_WIDTH//2, 520, ORANGE)
        draw_text(screen, "Setas - Mover  |  Espaço/Seta Cima - Pular  |  Enter - Confirmar", 20, SCREEN_WIDTH//2, 550, WHITE)
        
        pygame.display.flip()
        
        # Controles
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return None
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_UP:
                    menu_mov.play()
                    selected_index = (selected_index - 1) % len(CHARACTERS)
                elif event.key == pygame.K_DOWN:
                    menu_mov.play()
                    selected_index = (selected_index + 1) % len(CHARACTERS)
                elif event.key == pygame.K_RETURN or event.key == pygame.K_KP_ENTER:
                    menu_select.play()
                    return CHARACTERS[selected_index]