import random
 
 from manic_minelayers import ManicMinelayers

class stupidBot:
    """Joueur qui joue aléatoirement parmi les coups licites."""
 
    def __init__(self, jeu, joueur: int = 2):
        self.__jeu = jeu
        self.__joueur = joueur
        
    def choisir_coup(self) -> tuple[int, int]:
        return random.choice(self.__jeu.coups_legaux(self.__joueur))