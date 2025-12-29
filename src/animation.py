import pygame

class Animation:
    def __init__(self, image_path, frame_count, fps, loop=True):
        self.sheet = pygame.image.load(image_path).convert_alpha()
        self.frame_count = frame_count
        self.fps = fps
        self.loop = loop

        self.frames = []
        self.index = 0
        self.timer = 0

        self.load_frames()

    def load_frames(self):
        sheet_width = self.sheet.get_width()
        sheet_height = self.sheet.get_height()
        frame_width = sheet_width // self.frame_count

        for i in range(self.frame_count):
            frame = self.sheet.subsurface(
                pygame.Rect(
                    i * frame_width,
                    0,
                    frame_width,
                    sheet_height
                )
            )
            self.frames.append(frame)

    def update(self, dt):
        self.timer += dt
        if self.timer >= 1 / self.fps:
            self.timer = 0
            self.index += 1

            if self.index >= self.frame_count:
                if self.loop:
                    self.index = 0
                else:
                    self.index = self.frame_count - 1

    def get_frame(self):
        return self.frames[self.index]

    def reset(self):
        self.index = 0
        self.timer = 0

    def is_finished(self):
        return not self.loop and self.index == self.frame_count - 1
