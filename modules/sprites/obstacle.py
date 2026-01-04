"""
Obstacles: cactus and flying enemy (ptera).
"""

import random
import pygame


class Cactus(pygame.sprite.Sprite):
    def __init__(self, imagepaths, position=(600, 147), sizes=((40, 40), (40, 40)), speed=-10, **kwargs):
        super().__init__()

        self.images = []
        big_sheet = pygame.image.load(imagepaths[0]).convert_alpha()
        for i in range(3):
            frame = big_sheet.subsurface((i * 101, 0), (101, 101))
            self.images.append(pygame.transform.scale(frame, sizes[0]))

        small_sheet = pygame.image.load(imagepaths[1]).convert_alpha()
        for i in range(3):
            frame = small_sheet.subsurface((i * 68, 0), (68, 70))
            self.images.append(pygame.transform.scale(frame, sizes[1]))

        self.image = random.choice(self.images)
        self.rect = self.image.get_rect()
        self.rect.left, self.rect.bottom = position
        self.mask = pygame.mask.from_surface(self.image)

        self.speed = speed

    def draw(self, screen):
        screen.blit(self.image, self.rect)

    def update(self):
        self.rect = self.rect.move([self.speed, 0])
        if self.rect.right < 0:
            self.kill()


class Ptera(pygame.sprite.Sprite):
    def __init__(self, imagepath, position, size=(46, 40), speed=-10, **kwargs):
        super().__init__()

        self.images = []
        sheet = pygame.image.load(imagepath).convert_alpha()
        for i in range(2):
            frame = sheet.subsurface((i * 92, 0), (92, 81))
            self.images.append(pygame.transform.scale(frame, size))

        self.image_idx = 0
        self.image = self.images[self.image_idx]
        self.rect = self.image.get_rect()
        self.rect.left, self.rect.centery = position
        self.mask = pygame.mask.from_surface(self.image)

        self.speed = speed
        self.refresh_rate = 10
        self.refresh_counter = 0

    def draw(self, screen):
        screen.blit(self.image, self.rect)

    def update(self):
        if self.refresh_counter % self.refresh_rate == 0:
            self.image_idx = (self.image_idx + 1) % len(self.images)
            self._load_image()

        self.rect = self.rect.move([self.speed, 0])
        if self.rect.right < 0:
            self.kill()

        self.refresh_counter += 1

    def _load_image(self):
        self.image = self.images[self.image_idx]
        old_left, old_top = self.rect.left, self.rect.top
        self.rect = self.image.get_rect()
        self.rect.left, self.rect.top = old_left, old_top
        self.mask = pygame.mask.from_surface(self.image)
