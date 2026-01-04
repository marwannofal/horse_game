"""
Scene sprites: ground, clouds, scoreboard, parallax background.
"""

import pygame


class ParallaxLayer:
    def __init__(self, imagepath, screen_size, speed):
        self.image = pygame.image.load(imagepath).convert_alpha()
        self.image = pygame.transform.scale(self.image, screen_size)
        self.rect0 = self.image.get_rect()
        self.rect1 = self.image.get_rect()
        self.rect0.left, self.rect0.top = 0, 0
        self.rect1.left, self.rect1.top = self.rect0.right, 0
        self.speed = speed

    def set_speed(self, speed):
        self.speed = speed

    def update(self):
        self.rect0.left += self.speed
        self.rect1.left += self.speed
        if self.rect0.right < 0:
            self.rect0.left = self.rect1.right
        if self.rect1.right < 0:
            self.rect1.left = self.rect0.right

    def draw(self, screen):
        screen.blit(self.image, self.rect0)
        screen.blit(self.image, self.rect1)


class ParallaxBackground:
    def __init__(self, cfg):
        w, h = cfg.SCREENSIZE
        self.layers = [
            ParallaxLayer(cfg.IMAGE_PATHS["bg_sky"], (w, h), speed=-1),
            ParallaxLayer(cfg.IMAGE_PATHS["bg_far"], (w, h), speed=-2),
            ParallaxLayer(cfg.IMAGE_PATHS["bg_near"], (w, h), speed=-3),
        ]

    def set_base_speed(self, base_speed):
        # Negative speeds (move left). Scale per layer for depth.
        self.layers[0].set_speed(-max(1, int(base_speed * 0.10)))
        self.layers[1].set_speed(-max(1, int(base_speed * 0.20)))
        self.layers[2].set_speed(-max(1, int(base_speed * 0.35)))

    def update(self):
        for layer in self.layers:
            layer.update()

    def draw(self, screen):
        for layer in self.layers:
            layer.draw(screen)


class Ground(pygame.sprite.Sprite):
    def __init__(self, imagepath, position, **kwargs):
        super().__init__()
        self.image_0 = pygame.image.load(imagepath).convert_alpha()
        self.rect_0 = self.image_0.get_rect()
        self.rect_0.left, self.rect_0.bottom = position

        self.image_1 = pygame.image.load(imagepath).convert_alpha()
        self.rect_1 = self.image_1.get_rect()
        self.rect_1.left, self.rect_1.bottom = self.rect_0.right, self.rect_0.bottom

        self.speed = -10

    def update(self):
        self.rect_0.left += self.speed
        self.rect_1.left += self.speed

        if self.rect_0.right < 0:
            self.rect_0.left = self.rect_1.right
        if self.rect_1.right < 0:
            self.rect_1.left = self.rect_0.right

    def draw(self, screen):
        screen.blit(self.image_0, self.rect_0)
        screen.blit(self.image_1, self.rect_1)


class Cloud(pygame.sprite.Sprite):
    def __init__(self, imagepath, position, speed=-1, **kwargs):
        super().__init__()
        self.image = pygame.image.load(imagepath).convert_alpha()
        self.rect = self.image.get_rect()
        self.rect.left, self.rect.top = position
        self.speed = speed

    def draw(self, screen):
        screen.blit(self.image, self.rect)

    def update(self):
        self.rect = self.rect.move([self.speed, 0])
        if self.rect.right < 0:
            self.kill()


class Scoreboard(pygame.sprite.Sprite):
    def __init__(self, imagepath, position, size=(11, 13), is_highest=False, bg_color=None, **kwargs):
        super().__init__()
        self.images = []
        image = pygame.image.load(imagepath).convert_alpha()
        for i in range(12):
            self.images.append(pygame.transform.scale(image.subsurface((i * 20, 0), (20, 24)), size))

        self.image = pygame.Surface((size[0] * (8 if is_highest else 5), size[1]), pygame.SRCALPHA)
        self.rect = self.image.get_rect()
        self.rect.left, self.rect.top = position

        self.is_highest = is_highest
        self.bg_color = bg_color
        self.score = "00000"

    def set(self, score):
        self.score = str(score).zfill(5)

    def draw(self, screen):
        self.image.fill(self.bg_color)
        for idx, ch in enumerate(self.score):
            digit_img = self.images[int(ch)]
            if self.is_highest:
                self.image.blit(digit_img, ((idx + 3) * digit_img.get_rect().width, 0))
            else:
                self.image.blit(digit_img, (idx * digit_img.get_rect().width, 0))

        if self.is_highest:
            self.image.blit(self.images[-2], (0, 0))
            self.image.blit(self.images[-1], (digit_img.get_rect().width, 0))

        screen.blit(self.image, self.rect)
