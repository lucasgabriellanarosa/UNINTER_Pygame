import pygame
import os
from src.utils import resource_path

class Obstacle(pygame.sprite.Sprite):
    def __init__(self, x, y, type):
        super().__init__()
        self.type = type
        img_path = resource_path(os.path.join('assets', f'enemies/{type}', f'{type}.png'))

        # Slime tem velocidade 3, rato tem velocidade 6
        self.vel_x = 3 if type == 'slime' else 6
        self.direction = -1
        
        if os.path.exists(img_path):
            self.image = pygame.image.load(img_path).convert_alpha()
            self.image = pygame.transform.scale(self.image, (50, 50))
        else:
            self.image = pygame.Surface((40, 40))
            self.image.fill((255, 0, 0))
            
        self.original_image = self.image.copy()
        
        self.rect = self.image.get_rect(topleft=(x, y))

    def update(self, invisible_walls):
        # 1. Para andar
        self.rect.x += self.vel_x * self.direction
        
        # 2. Colisão com a barreira invisível
        if pygame.sprite.spritecollide(self, invisible_walls, False):
            self.direction *= -1
            self.rect.x += self.vel_x * self.direction * 2
        
        # 3. Gira o inimigo para ele virar para o lado que ele ta andando
        if self.direction == 1:
            self.image = pygame.transform.flip(self.original_image, True, False)
        else:
            self.image = self.original_image