import pygame


class AnimationSystem:
    """
    Système d'animation réutilisable pour toutes les entités.
    
    Usage:
        animator = AnimationSystem("sprite.png", frame_config)
        animator.play("walk_down")
        animator.update(dt)
        image = animator.get_current_frame()
    """
    
    def __init__(self, spritesheet_path, frame_config, animation_speed=0.15):
        """
        Args:
            spritesheet_path (str): Chemin vers l'image du spritesheet
            frame_config (dict): Dictionnaire {nom_anim: [(x,y,w,h), ...]}
            animation_speed (float): Temps en secondes entre chaque frame
        """
        # Chargement du spritesheet
        try:
            self.spritesheet = pygame.image.load(spritesheet_path).convert_alpha()
            print(f"✅ Spritesheet chargé : {spritesheet_path} ({self.spritesheet.get_width()}x{self.spritesheet.get_height()})")
        except pygame.error as e:
            print(f"❌ ERREUR chargement spritesheet '{spritesheet_path}': {e}")
            # Création d'un spritesheet de secours (carré rose)
            self.spritesheet = pygame.Surface((128, 128))
            self.spritesheet.fill((255, 0, 255))
        
        # Stockage des animations
        self.animations = {}
        self._load_animations(frame_config)
        
        # État de l'animation
        self.current_animation = None
        self.current_frame = 0
        self.animation_speed = animation_speed
        self.timer = 0.0
        
        # Sélectionner la première animation disponible
        if self.animations:
            self.current_animation = list(self.animations.keys())[0]
    
    def _load_animations(self, frame_config):
        """Découpe le spritesheet selon la config fournie"""
        for anim_name, frames_data in frame_config.items():
            frames = []
            
            for x, y, w, h in frames_data:
                try:
                    # Extraire la frame du spritesheet
                    frame_surface = self.spritesheet.subsurface(pygame.Rect(x, y, w, h))
                    frames.append(frame_surface)
                except ValueError as e:
                    print(f"⚠️ Frame invalide pour '{anim_name}' à ({x},{y},{w},{h}): {e}")
                    # Frame de secours
                    fallback = pygame.Surface((w, h))
                    fallback.fill((255, 0, 255))
                    frames.append(fallback)
            
            self.animations[anim_name] = frames
            print(f"  → Animation '{anim_name}' : {len(frames)} frames")
    
    def play(self, animation_name):
        """
        Change l'animation courante.
        Si l'animation est différente, repart de la frame 0.
        """
        if animation_name not in self.animations:
            print(f"⚠️ Animation '{animation_name}' introuvable ! Animations dispo : {list(self.animations.keys())}")
            return
        
        if animation_name != self.current_animation:
            self.current_animation = animation_name
            self.current_frame = 0
            self.timer = 0.0
    
    def update(self, dt):
        """
        Avance l'animation selon le temps écoulé.
        Appelle cette fonction UNIQUEMENT si tu veux animer (pas en idle).
        """
        if not self.current_animation or self.current_animation not in self.animations:
            return
        
        self.timer += dt
        
        # Changer de frame si assez de temps s'est écoulé
        if self.timer >= self.animation_speed:
            self.timer = 0.0
            
            frames = self.animations[self.current_animation]
            if frames:
                self.current_frame = (self.current_frame + 1) % len(frames)
    
    def get_current_frame(self):
        """
        Retourne la surface pygame de la frame actuelle.
        """
        if not self.current_animation or self.current_animation not in self.animations:
            # Retourner une surface vide de secours
            return pygame.Surface((32, 32))
        
        frames = self.animations[self.current_animation]
        
        if not frames:
            return pygame.Surface((32, 32))
        
        # S'assurer que l'index est valide
        if self.current_frame >= len(frames):
            self.current_frame = 0
        
        return frames[self.current_frame]
    
    def reset(self):
        """Remet l'animation à la première frame"""
        self.current_frame = 0
        self.timer = 0.0
    
    def set_speed(self, speed):
        """Change la vitesse d'animation (en secondes par frame)"""
        self.animation_speed = speed
    
    # ==================== MÉTHODES DE DEBUG ====================
    
    def get_info(self):
        """Retourne des infos de debug sur l'état actuel"""
        return {
            "current_anim": self.current_animation,
            "frame": self.current_frame,
            "total_frames": len(self.animations.get(self.current_animation, [])),
            "timer": round(self.timer, 2),
            "animations": list(self.animations.keys())
        }
    
    def draw_debug(self, surface, x, y):
        """Affiche des infos de debug à l'écran"""
        font = pygame.font.Font(None, 20)
        info = self.get_info()
        
        debug_lines = [
            f"Anim: {info['current_anim']}",
            f"Frame: {info['frame']}/{info['total_frames']}",
            f"Timer: {info['timer']}s",
        ]
        
        for i, line in enumerate(debug_lines):
            text = font.render(line, True, (255, 255, 0))
            surface.blit(text, (x, y + i * 20))