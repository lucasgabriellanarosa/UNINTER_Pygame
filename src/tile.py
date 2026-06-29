import pygame
import os
from src.utils import resource_path

# Para gerar cenário e inimigos
class Tile(pygame.sprite.Sprite):
    def __init__(self, x, y, tile_type):
        super().__init__()
        
        # Mapeamento: (nome_arquivo, pasta_pai)
        tile_data = {
            # Inimigos
            'A': ('mouse.png', 'mouse'),
            'B': ('slime.png', 'slime'),

            # Cenário
            'D': ('terrain_grass_block_bottom_left.png', 'grass'),
            'E': ('terrain_grass_block_bottom.png', 'grass'),
            'F': ('terrain_grass_block_bottom_right.png', 'grass'),
            'I': ('terrain_grass_block_top_left.png', 'grass'),
            'G': ('terrain_grass_block_top.png', 'grass'),
            'H': ('terrain_grass_block_top_right.png', 'grass'),
            'L': ('terrain_grass_horizontal_left.png', 'grass'),
            'J': ('terrain_grass_horizontal_middle.png', 'grass'),
            'K': ('terrain_grass_horizontal_right.png', 'grass'),

        }

        filename, folder = tile_data.get(tile_type, ('', ''))
        
        if filename:
            img_path = resource_path(os.path.join('assets', 'maps', folder, filename))
            if os.path.exists(img_path):
                raw_image = pygame.image.load(img_path).convert_alpha()
                self.image = pygame.transform.scale(raw_image, (50, 50))

            else:
                self.image = pygame.Surface((50, 50))
                self.image.fill((255, 0, 255))
        else:
            self.image = pygame.Surface((50, 50))
            self.image.fill((255, 0, 255))
            
        self.rect = self.image.get_rect(topleft=(x, y))