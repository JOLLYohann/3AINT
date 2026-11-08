import pygame

from mcts import mcts
from gui import GUI
from human import human
from manic_minelayers import ManicMinelayers

if __name__ == "__main__":
    pygame.init()
    ecran = pygame.display.set_mode((900, 500))
    pygame.display.set_caption("Manic Minelayers")

    jeu = ManicMinelayers()
    interface = GUI(jeu, ecran)

    # exemple : un humain (joueur 1, à la souris) contre la tactique gloutonne (joueur 2)
    joueur1 = human(jeu, 1, interface)
    joueur2 = mcts(jeu, 2)

    gagnant = interface.lancer_partie(joueur1, joueur2)
    print("Match nul !" if gagnant == jeu.nul() else f"Le joueur {gagnant} remporte la partie !")
    pygame.quit()