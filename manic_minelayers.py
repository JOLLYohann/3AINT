class ManicMinelayers:

    def __init__(self, nb_lignes=5, nb_colonnes=10):
        if nb_lignes < 1 or nb_colonnes < 2:
            raise ValueError("Le plateau doit avoir au moins 1 ligne et 2 colonnes.")
        self.__vide = 0
        self.__marque = 3
        self.__nul = 0
        self.__sauts_cavalier = (
            (-2, -1), (-2, 1), (-1, -2), (-1, 2),
            (1, -2), (1, 2), (2, -1), (2, 1),
        )
        self.__nb_lignes = nb_lignes
        self.__nb_colonnes = nb_colonnes
        self.__grille = []
        self.__positions = {}
        self.__joueur_courant = 1
        self.__vainqueur = None
        self.__historique = []
        self.reinitialiser()

    def reinitialiser(self):
        self.__grille = [[self.__vide] * self.__nb_colonnes for _ in range(self.__nb_lignes)]
        self.__positions = {1: None, 2: None}
        self.__joueur_courant = 1
        self.__vainqueur = None
        self.__historique = []

    def copie(self):
        autre = ManicMinelayers(self.__nb_lignes, self.__nb_colonnes)
        autre.__grille = [ligne[:] for ligne in self.__grille]
        autre.__positions = dict(self.__positions)
        autre.__joueur_courant = self.__joueur_courant
        autre.__vainqueur = self.__vainqueur
        autre.__historique = list(self.__historique)
        return autre

    def vide(self):
        return self.__vide

    def marque(self):
        return self.__marque

    def nul(self):
        return self.__nul

    def sauts_cavalier(self):
        return self.__sauts_cavalier

    def nb_lignes(self):
        return self.__nb_lignes

    def nb_colonnes(self):
        return self.__nb_colonnes

    def joueur_courant(self):
        return self.__joueur_courant

    def vainqueur(self):
        return self.__vainqueur

    def est_termine(self):
        return self.__vainqueur is not None

    def en_placement(self):
        return self.__positions[self.__joueur_courant] is None

    def nb_coups_joues(self):
        return len(self.__historique)

    def adversaire(self, joueur):
        return 3 - joueur

    def case(self, ligne, colonne):
        return self.__grille[ligne][colonne]

    def est_vide(self, ligne, colonne):
        return self.__grille[ligne][colonne] == self.__vide

    def est_marque(self, ligne, colonne):
        return self.__grille[ligne][colonne] == self.__marque

    def plateau(self):
        return tuple(tuple(ligne) for ligne in self.__grille)

    def position_pion(self, joueur):
        return self.__positions[joueur]

    def colonne_depart(self, joueur):
        return 0 if joueur == 1 else self.__nb_colonnes - 1

    def __est_dans_plateau(self, ligne, colonne):
        return 0 <= ligne < self.__nb_lignes and 0 <= colonne < self.__nb_colonnes

    def __sauts_depuis(self, position):
        l0, c0 = position
        resultat = []
        for dl, dc in self.__sauts_cavalier:
            l, c = l0 + dl, c0 + dc
            if self.__est_dans_plateau(l, c) and self.__grille[l][c] == self.__vide:
                resultat.append((l, c))
        return resultat

    def coups_legaux(self, joueur=None):
        if self.__vainqueur is not None:
            return []
        j = self.__joueur_courant if joueur is None else joueur
        position = self.__positions[j]
        if position is None:
            c = self.colonne_depart(j)
            return [(l, c) for l in range(self.__nb_lignes) if self.__grille[l][c] == self.__vide]
        return self.__sauts_depuis(position)

    def nb_deplacements(self, joueur):
        position = self.__positions[joueur]
        return 0 if position is None else len(self.__sauts_depuis(position))

    def jouer(self, coup):
        coup = (coup[0], coup[1])
        if self.__vainqueur is not None:
            raise ValueError("La partie est terminée.")
        if coup not in self.coups_legaux():
            raise ValueError(f"Coup illicite pour le joueur {self.__joueur_courant} : {coup}")
        joueur = self.__joueur_courant
        ancienne = self.__positions[joueur]
        if ancienne is not None:
            self.__grille[ancienne[0]][ancienne[1]] = self.__marque
        self.__grille[coup[0]][coup[1]] = joueur
        self.__positions[joueur] = coup
        self.__historique.append((joueur, ancienne, coup))
        self.__joueur_courant = self.adversaire(joueur)
        self.__mettre_a_jour_resultat()

    def annuler_coup(self):
        if not self.__historique:
            raise ValueError("Aucun coup à annuler.")
        joueur, ancienne, coup = self.__historique.pop()
        self.__grille[coup[0]][coup[1]] = self.__vide
        if ancienne is None:
            self.__positions[joueur] = None
        else:
            self.__grille[ancienne[0]][ancienne[1]] = joueur
            self.__positions[joueur] = ancienne
        self.__joueur_courant = joueur
        self.__vainqueur = None

    def __mettre_a_jour_resultat(self):
        if self.__positions[1] is None or self.__positions[2] is None:
            return
        mobilite_1 = self.nb_deplacements(1)
        mobilite_2 = self.nb_deplacements(2)
        if mobilite_1 == 0 and mobilite_2 == 0:
            self.__vainqueur = self.__nul
        elif mobilite_2 == 0:
            self.__vainqueur = 1
        elif mobilite_1 == 0:
            self.__vainqueur = 2

    def lancer_partie(self, joueur1, joueur2):
        joueurs = {1: joueur1, 2: joueur2}
        self.reinitialiser()
        while not self.est_termine():
            coup = joueurs[self.__joueur_courant].choisir_coup()
            if coup is None:
                return None
            self.jouer(coup)
        return self.__vainqueur
