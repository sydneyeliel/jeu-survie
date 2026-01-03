# src/systems/animationSystem.py
import pygame

class AnimationSystem:
    """Système d'animation réutilisable pour toutes les entités"""
    
    def __init__(self, spritesheet_path, frame_config):
        """
        frame_config = {
            "idle_down": [(x, y, w, h), ...],
            "walk_down": [(x, y, w, h), ...],
            ...
        }
        """
        self.spritesheet = pygame.image.load(spritesheet_path).convert_alpha()
        self.animations = {}
        self.current_animation = "idle_down"
        self.current_frame = 0
        self.animation_speed = 0.15  # secondes par frame
        self.timer = 0
        
        self._load_animations(frame_config)
    
    def _load_animations(self, config):
        for anim_name, frames_data in config.items():
            self.animations[anim_name] = [
                self.spritesheet.subsurface(pygame.Rect(x, y, w, h))
                for x, y, w, h in frames_data
            ]
    
    def play(self, animation_name):
        """Change l'animation si différente"""
        if animation_name != self.current_animation:
            self.current_animation = animation_name
            self.current_frame = 0
            self.timer = 0
    
    def update(self, dt):
        """Met à jour la frame courante"""
        self.timer += dt
        if self.timer >= self.animation_speed:
            self.timer = 0
            frames = self.animations.get(self.current_animation, [])
            if frames:
                self.current_frame = (self.current_frame + 1) % len(frames)
    
    def get_current_frame(self):
        frames = self.animations.get(self.current_animation, [])
        if frames:
            return frames[self.current_frame]
        return None