import random

class gloutonne:

    def __init__(self, jeu, joueur: int = 1, rayon: int = 2):
        self.__jeu = jeu
        self.__joueur = joueur
        self.__rayon = rayon

    def __cases_vides_autour(self, jeu, ligne: int, colonne: int) -> int:
        compteur = 0
        for l in range(ligne - self.__rayon, ligne + self.__rayon + 1):
            for c in range(colonne - self.__rayon, colonne + self.__rayon + 1):
                if (l, c) == (ligne, colonne):
                    continue
                if 0 <= l < jeu.nb_lignes() and 0 <= c < jeu.nb_colonnes() and jeu.est_vide(l, c):
                    compteur += 1
        return compteur

    def choisir_coup(self) -> tuple[int, int]:
        jeu = self.__jeu
        notes = [(self.__cases_vides_autour(jeu, l, c), (l, c)) for l, c in jeu.coups_legaux(self.__joueur)]
        note_max = max(note for note, _ in notes)
        return random.choice([coup for note, coup in notes if note == note_max])