"""
Game over screen: show replay button, wait for click or jump key.
"""

import sys
import pygame
from ..sprites import ParallaxBackground


def GameEndInterface(screen, cfg):
    replay_image = pygame.image.load(cfg.IMAGE_PATHS["replay"]).convert_alpha()
    replay_image = pygame.transform.scale(replay_image, (35, 31))
    replay_rect = replay_image.get_rect()
    replay_rect.centerx = cfg.SCREENSIZE[0] / 2
    replay_rect.top = cfg.SCREENSIZE[1] * 0.52

    gameover_image = pygame.image.load(cfg.IMAGE_PATHS["gameover"]).convert_alpha()
    gameover_image = pygame.transform.scale(gameover_image, (190, 11))
    gameover_rect = gameover_image.get_rect()
    gameover_rect.centerx = cfg.SCREENSIZE[0] / 2
    gameover_rect.centery = cfg.SCREENSIZE[1] * 0.35

    bg = ParallaxBackground(cfg)
    bg.set_base_speed(cfg.DEFAULT_SPEED)

    clock = pygame.time.Clock()
    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

            if event.type == pygame.KEYDOWN:
                if event.key in (pygame.K_SPACE, pygame.K_UP):
                    return True

            if event.type == pygame.MOUSEBUTTONDOWN:
                if replay_rect.collidepoint(pygame.mouse.get_pos()):
                    return True

        bg.update()
        screen.fill(cfg.BACKGROUND_COLOR)
        bg.draw(screen)

        screen.blit(replay_image, replay_rect)
        screen.blit(gameover_image, gameover_rect)

        pygame.display.update()
        clock.tick(cfg.FPS)
