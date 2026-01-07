import pygame
import os


class Audio:
    def __init__(self, sound_folder="assets/sounds"):
        pygame.mixer.init()
        self.sound_folder = sound_folder
        self.sounds = {}

    # ==================================================
    # MUSIQUE (celle que tu as déjà)
    # ==================================================
    def play_music(self, filename, volume=0.5, loop=-1):
        path = os.path.join(self.sound_folder, filename)

        if not os.path.exists(path):
            print(f"[AUDIO] Musique introuvable : {path}")
            return

        pygame.mixer.music.load(path)
        pygame.mixer.music.set_volume(volume)
        pygame.mixer.music.play(loop)

    def stop_music(self):
        pygame.mixer.music.stop()

    # ==================================================
    # SFX (SAFE : ne plante JAMAIS)
    # ==================================================
    def load_sound(self, name, filename, volume=0.7):
        path = os.path.join(self.sound_folder, filename)

        if not os.path.exists(path):
            print(f"[AUDIO] Son introuvable : {path}")
            return

        sound = pygame.mixer.Sound(path)
        sound.set_volume(volume)
        self.sounds[name] = sound

    def play_sfx(self, name):
        """
        Joue un son SI il existe.
        Sinon : ne fait rien (évite les crashs).
        """
        if name in self.sounds:
            self.sounds[name].play()
