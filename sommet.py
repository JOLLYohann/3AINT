import math
import random
import time

from manic_minelayers import ManicMinelayers

class sommet:
    # FONCTION sommet(position)
    # transforme la position de jeu en un sommet d'un arbre de recherche
    # ce sommet comportera des liens vers son parent et ses éventuels enfants
    # ainsi que les statistiques U et N et le joueur dont c'est le tour
    # (grâce à ces liens, la racine modélise à elle seule toute l'arborescence)
    def __init__(self, position, joueur: int,
                 parent: "sommet | None" = None, coup: tuple[int, int] | None = None):
        self.__position = position    # état du jeu (objet ManicMinelayers)
        self.__joueur = joueur        # joueur dont c'est le tour dans cette position
        self.__parent = parent        # None pour la racine de l'arborescence
        self.__coup = coup            # case jouée depuis le parent pour arriver ici (None pour la racine)
        self.__enfants = []           # enfants traités, i.e. déjà ajoutés à l'arbre
        self.__N = 0                  # N(x) : nombre de visites du sommet
        self.__U = 0                  # U(x) : nombre de victoires pour le joueur venant de jouer
        # coups dont l'enfant n'est pas encore traité (permet de savoir simplement
        # si le sommet est complètement déployé) ; liste vide si la partie est finie
        self.__coups_non_traites = position.coups_legaux(joueur)
        # la position d'un sommet ne change plus : on teste une seule fois si elle est finale
        self.__finale = position.est_termine()
        self.__gagnant = position.vainqueur()  

    # getters
    def get_position(self) -> ManicMinelayers:
        return self.__position

    def get_joueur(self) -> int:
        return self.__joueur

    # joueur venant de jouer : c'est de son point de vue que U(x) est compté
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

    # un sommet est complètement déployé si tous ses enfants ont été traités
    def est_completement_deploye(self) -> bool:
        return len(self.__coups_non_traites) == 0

    # mise à jour des statistiques (utilisée par la rétropropagation)
    def mettre_a_jour(self, resultat: int):
        # N(sommet) ← N(sommet) + 1
        self.__N += 1
        # SI résultat est une victoire pour le joueur correspondant au sommet ALORS
        #     U(sommet) ← U(sommet) + 1
        if resultat == self.get_joueur_precedent():  # match nul (0) : U inchangé
            self.__U += 1

    # ajoute comme enfant du sommet la position obtenue en jouant coup
    def ajouter_enfant(self, coup: tuple[int, int]) -> "sommet":
        self.__coups_non_traites.remove(coup)
        position_nouvelle = self.__position.copie()  # la position du parent n'est pas modifiée
        position_nouvelle.jouer(coup)
        enfant = sommet(position_nouvelle, 3 - self.__joueur, self, coup)  # c'est ensuite à l'adversaire de jouer
        self.__enfants.append(enfant)
        return enfant

    # UCB1(x) = U(x)/N(x) + C × sqrt(log(N(Parent(x))) / N(x))
    def ucb1(self, temperature: float) -> float:
        exploitation = self.__U / self.__N  # pourcentage de victoires
        exploration = temperature * math.sqrt(math.log(self.__parent.get_N()) / self.__N)  # grand si x peu visité
        return exploitation + exploration