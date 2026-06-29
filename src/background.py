import pygame
from src.settings import *

class Background:
    def __init__(self):
        self.sky = pygame.image.load('assets/maps/backgrounds/background_solid_sky.png').convert_alpha()
        self.clouds = pygame.image.load('assets/maps/backgrounds/background_clouds.png').convert_alpha()
        self.hills = pygame.image.load('assets/maps/backgrounds/background_fade_hills.png').convert_alpha()

        self.sky = pygame.transform.scale(self.sky, (SCREEN_WIDTH, SCREEN_HEIGHT))
        self.clouds = pygame.transform.scale(self.clouds, (SCREEN_WIDTH, SCREEN_HEIGHT))
        self.hills = pygame.transform.scale(self.hills, (SCREEN_WIDTH, SCREEN_HEIGHT))

    def draw(self, screen, camera_x):
        # Céu
        screen.blit(self.sky, (0, 0))

        # Nuvens 
        bg_x_distant = -(camera_x * 0.2) % SCREEN_WIDTH
        screen.blit(self.clouds, (bg_x_distant, 0))
        screen.blit(self.clouds, (bg_x_distant - SCREEN_WIDTH + 2, 0))

        # Montanhas
        bg_x_close = -(camera_x * 0.5) % SCREEN_WIDTH
        screen.blit(self.hills, (bg_x_close, 0))
        screen.blit(self.hills, (bg_x_close - SCREEN_WIDTH + 2, 0))





