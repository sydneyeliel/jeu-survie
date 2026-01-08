import pygame


class AnimationSystem:
    
    def __init__(self, spritesheet_path, frame_config, animation_speed=0.15):

        # Chargement du spritesheet
        try:
            self.spritesheet = pygame.image.load(spritesheet_path).convert_alpha()
        except pygame.error:
            # Spritesheet de secours
            self.spritesheet = pygame.Surface((128, 128))
            self.spritesheet.fill((255, 0, 255))
        
        # Animations
        self.animations = {}
        self._load_animations(frame_config)
        
        # État
        self.current_animation = None
        self.current_frame = 0
        self.animation_speed = animation_speed
        self.timer = 0.0
        
        # Première animation
        if self.animations:
            self.current_animation = list(self.animations.keys())[0]
    
    def _load_animations(self, frame_config):
        """Découpe le spritesheet"""
        for anim_name, frames_data in frame_config.items():
            frames = []
            
            for x, y, w, h in frames_data:
                try:
                    frame_surface = self.spritesheet.subsurface(pygame.Rect(x, y, w, h))
                    frames.append(frame_surface)
                except ValueError:
                    fallback = pygame.Surface((w, h))
                    fallback.fill((255, 0, 255))
                    frames.append(fallback)
            
            self.animations[anim_name] = frames
    
    def play(self, animation_name):
        """Change d'animation"""
        if animation_name not in self.animations:
            return
        
        if animation_name != self.current_animation:
            self.current_animation = animation_name
            self.current_frame = 0
            self.timer = 0.0
    
    def update(self, dt):
        """Met à jour la frame"""
        if not self.current_animation:
            return
        
        self.timer += dt
        
        if self.timer >= self.animation_speed:
            self.timer = 0.0
            frames = self.animations[self.current_animation]
            if frames:
                self.current_frame = (self.current_frame + 1) % len(frames)
    
    def get_current_frame(self):
        """Retourne la frame actuelle"""
        if not self.current_animation:
            return pygame.Surface((32, 32))
        
        frames = self.animations.get(self.current_animation, [])
        if not frames:
            return pygame.Surface((32, 32))
        
        if self.current_frame >= len(frames):
            self.current_frame = 0
        
        return frames[self.current_frame]
    
    def reset(self):
        """Reset animation"""
        self.current_frame = 0
        self.timer = 0.0
    
    def set_speed(self, speed):
        """Change la vitesse"""
        self.animation_speed = speed
