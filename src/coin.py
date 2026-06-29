import pygame
import os
from src.utils import resource_path

class Coin(pygame.sprite.Sprite):
    def __init__(self, x, y):
        super().__init__()
        self.image_front = pygame.image.load(resource_path(os.path.join('assets', 'coins', 'coin_gold.png'))).convert_alpha()
        self.image_side = pygame.image.load(resource_path(os.path.join('assets', 'coins', 'coin_gold_side.png'))).convert_alpha()
        
        self.image = self.image_front
        self.rect = self.image.get_rect(topleft=(x, y))
        self.timer = 0

    # Animação de girar
    def update(self):
        self.timer += 1
        if self.timer % 30 < 15:
            self.image = self.image_front
        else:
            self.image = self.image_side