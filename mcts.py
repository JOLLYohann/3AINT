import math
import random
import time

from manic_minelayers import ManicMinelayers
from sommet import sommet

class mcts:
    def __init__(self, jeu, joueur: int = 1, iterations_max: int = 1000,
                 temperature: float = math.sqrt(2), temps_max: float | None = None):
        self.__jeu = jeu
        self.__joueur = joueur
        self.__iterations_max = iterations_max
        self.__temperature = temperature
        self.__temps_max = temps_max

    def __selection_uct(self, racine: sommet) -> sommet:
        sommet_courant = racine
        while not sommet_courant.est_finale():
            if not sommet_courant.est_completement_deploye():
                return sommet_courant
            else:
                valeurs = [(enfant.ucb1(self.__temperature), enfant)
                           for enfant in sommet_courant.get_enfants()]
                valeur_max = max(v for v, _ in valeurs)
                sommet_courant = random.choice([e for v, e in valeurs if v == valeur_max])
        return sommet_courant

    def __expansion(self, sommet_selectionne: sommet) -> sommet:
        if sommet_selectionne.est_finale():
            return sommet_selectionne
        coup = random.choice(sommet_selectionne.get_coups_non_traites())
        x = sommet_selectionne.ajouter_enfant(coup)
        return x

    def __simulation(self, nouveau_sommet: sommet) -> int:
        if nouveau_sommet.est_finale():
            return nouveau_sommet.get_gagnant()
        position = nouveau_sommet.get_position().copie()
        while not position.est_termine():
            coup = random.choice(position.coups_legaux())
            position.jouer(coup)
        return position.vainqueur()

    def __retropropagation(self, nouveau_sommet: sommet, resultat: int):
        nouveau_sommet.mettre_a_jour(resultat)
        if nouveau_sommet.get_parent() is not None:
            self.__retropropagation(nouveau_sommet.get_parent(), resultat)

    def __meilleur_coup(self, racine: sommet) -> tuple[int, int]:
        meilleur = max(racine.get_enfants(), key=lambda enfant: enfant.get_N())
        return meilleur.get_coup()

    def __monte_carlo_tree_search(self, position: ManicMinelayers, joueur: int) -> tuple[int, int]:
        arbre = sommet(position.copie(), joueur)
        debut = time.time()
        iterations = 0
        while (iterations < self.__iterations_max and
               (self.__temps_max is None or time.time() - debut < self.__temps_max)):
            sommet_selectionne = self.__selection_uct(arbre)
            nouveau_sommet = self.__expansion(sommet_selectionne)
            resultat = self.__simulation(nouveau_sommet)
            self.__retropropagation(nouveau_sommet, resultat)
            iterations += 1
        return self.__meilleur_coup(arbre)

    def choisir_coup(self) -> tuple[int, int]:
        return self.__monte_carlo_tree_search(self.__jeu, self.__joueur)