"""
Game start screen: show horse idle + wait for jump key to start.
"""

import sys
import pygame
from ..sprites import Horse, ParallaxBackground


def GameStartInterface(screen, sounds, cfg):
    horse = Horse(cfg.IMAGE_PATHS["horse"])
    ground = pygame.image.load(cfg.IMAGE_PATHS["ground"]).convert_alpha()
    ground = pygame.transform.scale(ground, (ground.get_width(), ground.get_height()))
    ground_rect = ground.get_rect()
    ground_rect.left, ground_rect.bottom = cfg.SCREENSIZE[0] / 20, cfg.SCREENSIZE[1]

    bg = ParallaxBackground(cfg)
    bg.set_base_speed(cfg.DEFAULT_SPEED)

    clock = pygame.time.Clock()
    pressed = False

    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

            if event.type == pygame.KEYDOWN:
                if event.key in (pygame.K_SPACE, pygame.K_UP):
                    pressed = True
                    horse.jump(sounds)

        horse.update()
        bg.update()

        screen.fill(cfg.BACKGROUND_COLOR)
        bg.draw(screen)
        screen.blit(ground, ground_rect)
        horse.draw(screen)

        pygame.display.update()
        clock.tick(cfg.FPS)

        if (not horse.is_jumping) and pressed:
            return True
