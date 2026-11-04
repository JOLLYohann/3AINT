from manic_minelayers import ManicMinelayers

class human:
    """Joueur humain : demande la case visée (ligne et colonne, numérotées à partir de 1)."""
 
    def __init__(self, jeu, joueur: int = 1):
        self.__jeu = jeu
        self.__joueur = joueur
 
    def choisir_coup(self) -> tuple[int, int]:
        while True:
            saisie = input(f"Joueur {self.__joueur}, choisissez une case "
                           f"(ligne colonne, ex : 3 1) : ").split()
            try:
                coup = (int(saisie[0]) - 1, int(saisie[1]) - 1)
            except (ValueError, IndexError):
                print("Entrée invalide : entrez deux nombres (ligne puis colonne).")
                continue
            if coup in self.__jeu.coups_legaux(self.__joueur):
                return coup
            print("Coup impossible (case occupée ou marquée).")