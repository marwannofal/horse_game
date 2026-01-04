"""
Horse Run: Chrome dino-style runner with cowboy/desert theme.
Controls:
- Jump: SPACE / UP
- Duck: DOWN (hold)
- Speed up: RIGHT arrow
- Slow down: LEFT arrow
"""

import sys
import random
import pygame
import cfg
from modules import *


def clamp(v, lo, hi):
    return max(lo, min(hi, v))


def main(highest_score):
    pygame.init()
    screen = pygame.display.set_mode(cfg.SCREENSIZE)
    pygame.display.set_caption("Horse Run 🐎")

    # Load sounds
    sounds = {k: pygame.mixer.Sound(v) for k, v in cfg.AUDIO_PATHS.items()}

    # Start screen
    GameStartInterface(screen, sounds, cfg)

    # Game state
    score = 0
    score_board = Scoreboard(cfg.IMAGE_PATHS["numbers"], position=(534, 15), bg_color=cfg.BACKGROUND_COLOR)
    highest_score_board = Scoreboard(
        cfg.IMAGE_PATHS["numbers"], position=(435, 15), bg_color=cfg.BACKGROUND_COLOR, is_highest=True
    )

    horse = Horse(cfg.IMAGE_PATHS["horse"])
    ground = Ground(cfg.IMAGE_PATHS["ground"], position=(0, cfg.SCREENSIZE[1]))
    bg = ParallaxBackground(cfg)

    clouds = pygame.sprite.Group()
    cacti = pygame.sprite.Group()
    pteras = pygame.sprite.Group()

    # Speed is controlled by LEFT/RIGHT arrows
    game_speed = cfg.DEFAULT_SPEED

    cheat_mode = False  # Press P to toggle invincibility

    add_obstacle_timer = 0
    score_timer = 0

    clock = pygame.time.Clock()

    while True:
        # --- Input
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

            if event.type == pygame.KEYDOWN:
                if event.key in (pygame.K_SPACE, pygame.K_UP):
                    horse.jump(sounds)
                elif event.key == pygame.K_DOWN:
                    horse.duck()

                # Speed control
                elif event.key == pygame.K_RIGHT:
                    game_speed = clamp(game_speed + cfg.SPEED_STEP, cfg.MIN_SPEED, cfg.MAX_SPEED)
                elif event.key == pygame.K_LEFT:
                    game_speed = clamp(game_speed - cfg.SPEED_STEP, cfg.MIN_SPEED, cfg.MAX_SPEED)

                # Cheat toggle
                elif event.key == pygame.K_p:
                    cheat_mode = not cheat_mode
                    # Optional: small sound feedback using point sound
                    sounds["point"].play()

            if event.type == pygame.KEYUP:
                if event.key == pygame.K_DOWN:
                    horse.unduck()

        # --- Apply speed to moving elements
        ground.speed = -game_speed
        bg.set_base_speed(game_speed)

        # --- Spawn clouds (slightly faster when speed increases)
        if len(clouds) < 5 and random.randrange(0, 260) == 10:
            cloud_speed = -max(1, game_speed // 12)
            clouds.add(Cloud(cfg.IMAGE_PATHS["cloud"], position=(cfg.SCREENSIZE[0], random.randrange(20, 70)), speed=cloud_speed))

        # --- Spawn obstacles (more often when speed increases)
        add_obstacle_timer += 1

        min_delay = max(30, 110 - game_speed * 3)
        max_delay = max(60, 180 - game_speed * 2)

        if add_obstacle_timer > random.randrange(min_delay, max_delay):
            add_obstacle_timer = 0
            r = random.randrange(0, 10)

            if 5 <= r <= 7:
                cacti.add(Cactus(cfg.IMAGE_PATHS["cacti"], speed=-game_speed))
            else:
                ys = [cfg.SCREENSIZE[1] * 0.82, cfg.SCREENSIZE[1] * 0.70, cfg.SCREENSIZE[1] * 0.55]
                pteras.add(Ptera(cfg.IMAGE_PATHS["ptera"], position=(600, random.choice(ys)), speed=-game_speed))

        # --- Update
        horse.update()
        ground.update()
        bg.update()

        clouds.update()
        cacti.update()
        pteras.update()

        # --- Score (slightly faster scoring at higher speed)
        score_timer += 1
        if score_timer > (cfg.FPS // 12):
            score_timer = 0
            score += max(1, game_speed // 8)
            score = min(score, 99999)

            if score > highest_score:
                highest_score = score

            if score % 100 == 0:
                sounds["point"].play()

        # --- Collision
        if not cheat_mode:
            for item in cacti:
                if pygame.sprite.collide_mask(horse, item):
                    horse.die(sounds)

            for item in pteras:
                if pygame.sprite.collide_mask(horse, item):
                    horse.die(sounds)


        # --- Draw
        screen.fill(cfg.BACKGROUND_COLOR)
        bg.draw(screen)

        ground.draw(screen)
        clouds.draw(screen)
        cacti.draw(screen)
        pteras.draw(screen)

        horse.draw(screen)

        score_board.set(score)
        highest_score_board.set(highest_score)
        score_board.draw(screen)
        highest_score_board.draw(screen)

        pygame.display.update()
        clock.tick(cfg.FPS)

        if horse.is_dead:
            break

    return GameEndInterface(screen, cfg), highest_score


if __name__ == "__main__":
    highest_score = 0
    while True:
        flag, highest_score = main(highest_score)
        if not flag:
            break
