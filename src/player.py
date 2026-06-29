import pygame
import os
from src.settings import *
from src.utils import resource_path

pygame.mixer.init()

# Sons de pulo
try:
    jump_sound = pygame.mixer.Sound(resource_path(os.path.join('assets', 'sounds', 'sfx_jump.ogg')))
    high_jump_sound = pygame.mixer.Sound(resource_path(os.path.join('assets', 'sounds', 'sfx_jump-high.ogg')))
except Exception as e:
    print(f"Erro ao carregar sons: {e}")

class Player(pygame.sprite.Sprite):
    def __init__(self, char):
        super().__init__()
        keys = pygame.key.get_pressed()

        # 1. Características do personagem
        char_data = CHARACTERS_DATA[char]
        char_name = char_data['color']
        self.char_name = char_name 
        self.facing_right = True
        self.vidas = 2 if char_name == "Green" else 1
        self.vel_x = 0
        self.speed = 3.5
        self.gravity = 0.8
        self.vel_y = 0
        
        # Invulnerabilidade momentânea de dano
        self.invulnerable = False
        self.invul_timer = 0

        # 2. Animações
        self.animations = {
            'idle': self.load_image('idle.png'),
            'walk': [self.load_image('walk_a.png'), self.load_image('walk_b.png')],
            'jump': self.load_image('jump.png'),
            'hit': self.load_image('hit.png'),
        }

        self.frame_index = 0
        self.animation_speed = 0.15 
        
        self.image = self.animations['idle']
        self.rect = self.image.get_rect()
        self.rect.midbottom = (SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2)

        # Animação de dano
        self.is_hit = False
        self.hit_timer = 0
        
        # Lógica de dano
        self.stunned = False
        self.stun_timer = 0

        if self.is_hit:
            self.stunned = True
            self.stun_timer = 15 # Duração do efeito
            self.is_hit = False # Reseta o estado para não entrar aqui toda hora

        if self.stun_timer > 0:
            self.stun_timer -= 1
        else:
            self.stunned = False
        
        # Só permite movimento se não estiver atordoado (stunned)
        if not self.stunned:
            self.vel_x = 0
            if keys[pygame.K_LEFT]: 
                self.vel_x = -self.speed
                self.facing_right = False
            if keys[pygame.K_RIGHT]: 
                self.vel_x = self.speed
                self.facing_right = True
        
    def load_image(self, filename):
        path = resource_path(os.path.join('assets', 'characters', self.char_name, filename))
        if os.path.exists(path):
            raw_image = pygame.image.load(path).convert_alpha()
            w, h = raw_image.get_size()
            cut_area = pygame.Rect(20, 25, w - 40, h - 25)
            clean_img = pygame.Surface(cut_area.size, pygame.SRCALPHA)
            clean_img.blit(raw_image, (0, 0), cut_area)
            return pygame.transform.scale(clean_img, (50, 50))
        else:
            surf = pygame.Surface((50, 50))
            surf.fill((0, 255, 0))
            return surf

    def animate(self):
        # Prioridade 1: Se acabou de levar dano
        if self.is_hit:
            self.image = self.animations['hit']
            self.hit_timer += 1
            if self.hit_timer > 30: # Fica na animação de hit por cerca de 0.5 segundos
                self.is_hit = False
                self.hit_timer = 0
        
        # Prioridade 2: Movimento normal
        elif self.vel_y != 0: 
            self.image = self.animations['jump']
        elif self.vel_x != 0: 
            self.frame_index += self.animation_speed
            if self.frame_index >= len(self.animations['walk']):
                self.frame_index = 0
            self.image = self.animations['walk'][int(self.frame_index)]
        else: 
            self.image = self.animations['idle']

        if not self.facing_right:
            self.image = pygame.transform.flip(self.image, True, False)
        
    # Atualizações do personagem
    def update(self, tiles):
        # Timer de imunidade
        if self.invulnerable:
            self.invul_timer += 1
            if self.invul_timer > 60: 
                self.invulnerable = False
                self.invul_timer = 0

        keys = pygame.key.get_pressed()

        # Só permite definir vel_x com as teclas se não estiver sob impacto
        if self.stun_timer > 0:
            self.stun_timer -= 1
            self.vel_x = self.impact_x  # Impulso de dano
        else:
            self.vel_x = 0 # Reseta o movimento normal
            if keys[pygame.K_LEFT]: 
                self.vel_x = -self.speed
                self.facing_right = False
            if keys[pygame.K_RIGHT]: 
                self.vel_x = self.speed
                self.facing_right = True 

        # Gravidade
        self.vel_y += self.gravity
        # Lógica de gravidade especial para Yellow
        self.gravity = 0.1 if (keys[pygame.K_UP] or keys[pygame.K_SPACE]) and self.char_name == "Yellow" and self.vel_y > 0 else 0.8

        # Lógica de morte no void
        if self.rect.top > SCREEN_HEIGHT + 250:
            self.vidas = 0
            
        # Movimento e Colisões (X)
        self.rect.x += self.vel_x
        for tile in pygame.sprite.spritecollide(self, tiles, False):
            if self.vel_x > 0: self.rect.right = tile.rect.left
            elif self.vel_x < 0: self.rect.left = tile.rect.right

        # Movimento e Colisões (Y)
        self.rect.y += self.vel_y
        for tile in pygame.sprite.spritecollide(self, tiles, False):
            if self.vel_y > 0:
                self.rect.bottom = tile.rect.top
                self.vel_y = 0
            elif self.vel_y < 0:
                self.rect.top = tile.rect.bottom
                self.vel_y = 0

        # Pulo
        self.space_pressed = False 

        if keys[pygame.K_UP] or keys[pygame.K_SPACE]:
            if not self.space_pressed:
                self.rect.y += 1
                if pygame.sprite.spritecollide(self, tiles, False):
                    if self.char_name == "Purple":
                        high_jump_sound.play()
                        self.vel_y = -20
                    else:
                        jump_sound.play()
                        self.vel_y = -15
                self.rect.y -= 1
            self.space_pressed = True
        else:
            self.space_pressed = False
            
        self.animate() 

    # Lógica de Dano
    def hurt(self):
        if not self.invulnerable:
            self.vidas -= 1
            self.invulnerable = True
            self.is_hit = True
            self.vel_y = -10
            self.impact_x = -5 if self.facing_right else 5
            self.stun_timer = 20 