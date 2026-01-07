import pygame
from menu import Menu
from game import Game
from audio import Audio


def main():
    pygame.init()
    screen = pygame.display.set_mode((1280, 720))
    pygame.display.set_caption("Island Survival")

    audio = Audio("assets/sounds")

    # Charger sons
    #audio.load_sound("move", "move.wav")
    #audio.load_sound("select", "select.wav")
    #audio.load_sound("footstep", "footstep.wav")

    # Musique menu
    #audio.play_music("coc.mp3", volume=0.5,)

    menu = Menu(screen, audio)
    clock = pygame.time.Clock()
    running = True

    while running:
        clock.tick(60)
        events = pygame.event.get()

        for event in events:
            if event.type == pygame.QUIT:
                running = False

        action = menu.update(events)
        menu.draw()

        if action == "start":
            audio.stop_music()
            game = Game(audio)
            game.run()
            audio.play_music("menu_music.mp3")

        elif action == "quit":
            running = False

    pygame.quit()


if __name__ == "__main__":
    main()
