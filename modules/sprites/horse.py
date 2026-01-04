"""
Horse player sprite (run, duck, jump, collide mask).
"""

import pygame


class Horse(pygame.sprite.Sprite):
    def __init__(self, imagepaths, position=(40, 147), run_size=(44, 47), duck_size=(59, 47)):
        super().__init__()

        # Load frames from sprite sheets
        self.images = []
        run_sheet = pygame.image.load(imagepaths[0]).convert_alpha()
        duck_sheet = pygame.image.load(imagepaths[1]).convert_alpha()

        # Assumption: run_sheet has 5 frames in a single row
        run_frame_w = run_sheet.get_width() // 5
        run_frame_h = run_sheet.get_height()
        for i in range(5):
            frame = run_sheet.subsurface((i * run_frame_w, 0), (run_frame_w, run_frame_h))
            self.images.append(pygame.transform.scale(frame, run_size))

        # Assumption: duck_sheet has 2 frames in a single row
        duck_frame_w = duck_sheet.get_width() // 2
        duck_frame_h = duck_sheet.get_height()
        for i in range(2):
            frame = duck_sheet.subsurface((i * duck_frame_w, 0), (duck_frame_w, duck_frame_h))
            self.images.append(pygame.transform.scale(frame, duck_size))

        self.image_idx = 0
        self.image = self.images[self.image_idx]
        self.rect = self.image.get_rect()
        self.rect.left, self.rect.bottom = position
        self.mask = pygame.mask.from_surface(self.image)

        # State
        self.init_position = position
        self.refresh_rate = 5
        self.refresh_counter = 0

        self.jump_speed = 11.5
        self.gravity = 0.6

        self.is_jumping = False
        self.is_ducking = False
        self.is_dead = False
        self.movement = [0, 0]

    def jump(self, sounds):
        if self.is_dead or self.is_jumping:
            return
        sounds["jump"].play()
        self.is_jumping = True
        self.movement[1] = -1 * self.jump_speed

    def duck(self):
        if self.is_jumping or self.is_dead:
            return
        self.is_ducking = True

    def unduck(self):
        self.is_ducking = False

    def die(self, sounds):
        if self.is_dead:
            return
        sounds["die"].play()
        self.is_dead = True

    def draw(self, screen):
        screen.blit(self.image, self.rect)

    def _load_image(self):
        self.image = self.images[self.image_idx]
        old_left, old_top = self.rect.left, self.rect.top
        self.rect = self.image.get_rect()
        self.rect.left, self.rect.top = old_left, old_top
        self.mask = pygame.mask.from_surface(self.image)

    def update(self):
        if self.is_dead:
            # Use a stable frame when dead (pick one run frame)
            self.image_idx = 0
            self._load_image()
            return

        if self.is_jumping:
            self.movement[1] += self.gravity
            self.image_idx = 0
            self._load_image()
            self.rect = self.rect.move(self.movement)

            if self.rect.bottom >= self.init_position[1]:
                self.rect.bottom = self.init_position[1]
                self.is_jumping = False

        elif self.is_ducking:
            if self.refresh_counter % self.refresh_rate == 0:
                # Duck frames are at the end: indexes 5 and 6
                self.image_idx = 5 if self.image_idx == 6 else 6
                self._load_image()

        else:
            if self.refresh_counter % self.refresh_rate == 0:
                # Cycle through run frames: 1,2,3 like the dino logic
                if self.image_idx == 1:
                    self.image_idx = 2
                elif self.image_idx == 2:
                    self.image_idx = 3
                else:
                    self.image_idx = 1
                self._load_image()

        self.refresh_counter += 1
