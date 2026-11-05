import math
import random
import time

from manic_minelayers import ManicMinelayers

class sommet:
    def __init__(self, position, joueur: int,
                 parent: "sommet | None" = None, coup: tuple[int, int] | None = None):
        self.__position = position
        self.__joueur = joueur
        self.__parent = parent
        self.__coup = coup
        self.__enfants = []
        self.__N = 0
        self.__U = 0
        self.__coups_non_traites = position.coups_legaux(joueur)
        self.__finale = position.est_termine()
        self.__gagnant = position.vainqueur()  

    def get_position(self) -> ManicMinelayers:
        return self.__position

    def get_joueur(self) -> int:
        return self.__joueur

    def get_joueur_precedent(self) -> int:
        return 3 - self.__joueur

    def get_parent(self) -> "sommet | None":
        return self.__parent

    def get_coup(self) -> tuple[int, int] | None:
        return self.__coup

    def get_enfants(self) -> list["sommet"]:
        return self.__enfants

    def get_N(self) -> int:
        return self.__N

    def get_U(self) -> int:
        return self.__U  

    def get_coups_non_traites(self) -> list[tuple[int, int]]:
        return self.__coups_non_traites

    def est_finale(self) -> bool:
        return self.__finale

    def get_gagnant(self) -> int | None:
        return self.__gagnant

    def est_completement_deploye(self) -> bool:
        return len(self.__coups_non_traites) == 0

    def mettre_a_jour(self, resultat: int):
        self.__N += 1
        if resultat == self.get_joueur_precedent():
            self.__U += 1

    def ajouter_enfant(self, coup: tuple[int, int]) -> "sommet":
        self.__coups_non_traites.remove(coup)
        position_nouvelle = self.__position.copie()
        position_nouvelle.jouer(coup)
        enfant = sommet(position_nouvelle, 3 - self.__joueur, self, coup)
        self.__enfants.append(enfant)
        return enfant

    def ucb1(self, temperature: float) -> float:
        exploitation = self.__U / self.__N
        exploration = temperature * math.sqrt(math.log(self.__parent.get_N()) / self.__N)
        return exploitation + exploration