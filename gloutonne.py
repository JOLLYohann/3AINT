import random

class gloutonne:

    def __init__(self, jeu, joueur: int = 1, rayon: int = 2):
        self._jeu = jeu
        self._joueur = joueur
        self._rayon = rayon

    def cases_vides_autour(self, jeu, ligne: int, colonne: int) -> int:
        compteur = 0
        for l in range(ligne - self._rayon, ligne + self._rayon + 1):
            for c in range(colonne - self._rayon, colonne + self._rayon + 1):
                if (l, c) == (ligne, colonne):
                    continue
                if 0 <= l < jeu.nb_lignes() and 0 <= c < jeu.nb_colonnes() and jeu.est_vide(l, c):
                    compteur += 1
        return compteur

    def choisir_coup(self, jeu=None) -> tuple[int, int]:
        if jeu is None:
            jeu = self._jeu
        notes = [(self.cases_vides_autour(jeu, l, c), (l, c)) for l, c in jeu.coups_legaux(self._joueur)]
        note_max = max(note for note, _ in notes)
        return random.choice([coup for note, coup in notes if note == note_max])