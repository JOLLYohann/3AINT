from manic_minelayers import ManicMinelayers

class human:
    def __init__(self, jeu, joueur: int = 1, interface=None):
        self.__jeu = jeu
        self.__joueur = joueur
        self.__interface = interface
 
    def choisir_coup(self) -> tuple[int, int]:
        coups = self.__jeu.coups_legaux(self.__joueur)
        while True:
            case = self.__interface.attendre_clic(coups)
            if case in coups:
                return case