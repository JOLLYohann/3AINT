import math

from manic_minelayers import ManicMinelayers

class minMax:
    def __init__(self, jeu, joueur: int = 1, profondeur_max: int = 4,
                 elagage: bool = True, heuristique: int = 1):
        self.__jeu = jeu
        self.__joueur = joueur 
        self.__profondeur_max = profondeur_max
        self.__elagage = elagage
        self.__heuristique = heuristique 

    # fonction d'utilité : appelée uniquement quand la position est finale
    def utilite(self, position) -> float:
        gagnant = position.vainqueur()
        if gagnant == 1:
            return 1000
        if gagnant == 2:
            return -1000
        return 0  # Match nul

    # heuristique 1 différence du nombre de sauts possibles de chaque pion
    def heuristique1(self, position) -> float:
        return float(position.nb_deplacements(1) - position.nb_deplacements(2))

    # distance entre le pion du joueur et chaque case vide qu'il peut atteindre
    def distances_depuis(self, position, joueur: int) -> dict[tuple[int, int], int]:
        depart = position.position_pion(joueur)
        if depart is None:
            return {}
        distances = {depart: 0}
        file = [depart]
        i = 0
        while i < len(file):
            case = file[i]
            i += 1
            for dl, dc in position.get_sauts_cavalier():
                voisine = (case[0] + dl, case[1] + dc)
                if (0 <= voisine[0] < position.nb_lignes() and 0 <= voisine[1] < position.nb_colonnes() and position.est_vide(*voisine) and voisine not in distances):
                    distances[voisine] = distances[case] + 1
                    file.append(voisine)
        return distances

    # heuristique 2 nombre de cases que le joueur 1 atteint avant le joueur 2 moins le nombre de cases que le joueur 2 atteint avant le joueur 1
    def heuristique2(self, position) -> float:
        if position.position_pion(1) is None or position.position_pion(2) is None:
            return 0
        distances_1 = self.distances_depuis(position, 1)
        distances_2 = self.distances_depuis(position, 2)
        score = 0
        for case, d1 in distances_1.items():
            if d1 > 0 and (case not in distances_2 or d1 < distances_2[case]):
                score += 1
        for case, d2 in distances_2.items():
            if d2 > 0 and (case not in distances_1 or d2 < distances_1[case]):
                score -= 1
        return float(score)

    # fonction heuristique : toujours du point de vue du Joueur 1 (MAX)
    def heuristique(self, position) -> float:
        if self.__heuristique == 1:
            return self.heuristique1(position)
        elif self.__heuristique == 2:
            return self.heuristique2(position)

    # crée et retourne positionNouvelle en jouant coup
    def joueCoup(self, position, joueur: int, coup: tuple[int, int]) -> ManicMinelayers:
        position_nouvelle = position.copie()
        position_nouvelle.jouer(coup)
        return position_nouvelle

    # MinMax
    def executer_minMax(
        self,
        position,
        joueur: int, 
        profondeur: int,
        alpha: float = -math.inf,
        beta: float = math.inf
    ) -> tuple[float, tuple[int, int] | None]:

        # SI position est finale ALORS RETOURNER utilité, None
        if position.est_termine():
            return self.utilite(position), None

        # SINON SI profondeur == 0 ALORS RETOURNER heuristique, None
        elif profondeur == 0:
            return self.heuristique(position), None

        # SINON SI joueur == 1 (Joueur MAX)
        elif joueur == 1:  # MAX
            valeurMaxi = -math.inf
            coupMaxi = None
            for coup in position.coups_legaux():
                positionNouvelle = self.joueCoup(position, joueur, coup)
                valeur, _ = self.executer_minMax(positionNouvelle, 2, profondeur - 1, alpha, beta)  # on met l'adversaire en paramètre donc ici, 2 (MIN)

                if valeur > valeurMaxi:
                    valeurMaxi = valeur
                    coupMaxi = coup

                if self.__elagage:
                    alpha = max(alpha, valeur)
                    if valeur >= beta:
                        return valeurMaxi, coupMaxi
            return valeurMaxi, coupMaxi

        # SINON (joueur == 2, Joueur MIN)
        else:  # MIN
            valeurMini = math.inf
            coupMini = None
            for coup in position.coups_legaux():
                positionNouvelle = self.joueCoup(position, joueur, coup)
                valeur, _ = self.executer_minMax(positionNouvelle, 1, profondeur - 1, alpha, beta)  # on met l'adversaire en paramètre donc ici, 1 (MAX)

                if valeur < valeurMini:
                    valeurMini = valeur
                    coupMini = coup

                if self.__elagage:
                    beta = min(beta, valeur)
                    if valeur <= alpha:
                        return valeurMini, coupMini
            return valeurMini, coupMini

    # méthode commune à toutes les classes de joueurs 
    def choisir_coup(self) -> tuple[int, int]:
        _, coup = self.executer_minMax(self.__jeu, self.__joueur, self.__profondeur_max)
        return coup