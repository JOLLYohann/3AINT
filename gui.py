import pygame

class GUI:
    def __init__(self, jeu, screen):
        self.__jeu = jeu
        self.screen = screen
        self.font_small = pygame.font.SysFont(None, 28)
        self.font = pygame.font.SysFont(None, 36)

    def afficher(self, coups_jouables=None):
        jeu = self.__jeu
        m, n = jeu.nb_lignes(), jeu.nb_colonnes()
        largeur, hauteur = self.screen.get_size()
        marge = min(largeur, hauteur) // 10
        case = min((largeur - 2 * marge) // n, (hauteur - 2 * marge) // m)
        x0 = (largeur - n * case) // 2
        y0 = (hauteur - m * case) // 2

        self.screen.fill((30, 30, 46))

        # Cases marquées
        for l in range(m):
            for c in range(n):
                if jeu.est_marque(l, c):
                    rect = pygame.Rect(x0 + c * case, y0 + l * case, case, case)
                    pygame.draw.rect(self.screen, (80, 80, 100), rect)

        # Grille
        for i in range(m + 1):
            pygame.draw.line(self.screen, (200, 200, 200),
                             (x0, y0 + i * case), (x0 + n * case, y0 + i * case), 2)
        for j in range(n + 1):
            pygame.draw.line(self.screen, (200, 200, 200),
                             (x0 + j * case, y0), (x0 + j * case, y0 + m * case), 2)

        # Surlignage des coups jouables
        if coups_jouables:
            for (l, c) in coups_jouables:
                rect = pygame.Rect(x0 + c * case, y0 + l * case, case, case)
                overlay = pygame.Surface((case, case), pygame.SRCALPHA)
                overlay.fill((255, 255, 100, 50))
                self.screen.blit(overlay, rect)
                pygame.draw.rect(self.screen, (255, 255, 100), rect, 2)

        # Pions
        couleurs = {1: (204, 0, 0), 2: (0, 0, 204)}
        rayon = case // 3
        for joueur in (1, 2):
            pos = jeu.position_pion(joueur)
            if pos is not None:
                l, c = pos
                centre = (x0 + c * case + case // 2, y0 + l * case + case // 2)
                pygame.draw.circle(self.screen, couleurs[joueur], centre, rayon)
                pygame.draw.circle(self.screen, (255, 255, 255), centre, rayon, 2)

        # Numéros de colonnes
        for c in range(n):
            num = self.font_small.render(str(c + 1), True, (180, 180, 180))
            centre = (x0 + c * case + case // 2, y0 + m * case + 20)
            self.screen.blit(num, num.get_rect(center=centre))

        # Texte d'état
        if jeu.est_termine():
            v = jeu.vainqueur()
            msg = "Nul !" if v == jeu.nul() else f"Joueur {v} gagne !"
            texte = self.font.render(msg, True, (255, 255, 255))
        else:
            j = jeu.joueur_courant()
            if jeu.en_placement():
                texte = self.font.render(f"Joueur {j} : placez votre pion", True, couleurs[j])
            else:
                texte = self.font.render(f"Joueur {j} : à vous de jouer", True, couleurs[j])
        self.screen.blit(texte, (10, 10))

    def attendre_clic(self, coups):
        m, n = self.__jeu.nb_lignes(), self.__jeu.nb_colonnes()
        largeur, hauteur = self.screen.get_size()
        marge = min(largeur, hauteur) // 10
        case = min((largeur - 2 * marge) // n, (hauteur - 2 * marge) // m)
        x0 = (largeur - n * case) // 2
        y0 = (hauteur - m * case) // 2
        clock = pygame.time.Clock()

        while True:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    raise SystemExit
                if event.type == pygame.MOUSEBUTTONDOWN:
                    mx, my = event.pos
                    col = (mx - x0) // case
                    ligne = (my - y0) // case
                    if 0 <= ligne < m and 0 <= col < n:
                        return (ligne, col)

            self.afficher(coups_jouables=coups)
            pygame.display.flip()
            clock.tick(60)
    
    def attendre_fin(self):
        clock = pygame.time.Clock()
        while True:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    raise SystemExit
                if event.type in (pygame.MOUSEBUTTONDOWN, pygame.KEYDOWN):
                    return
            self.afficher()
            pygame.display.flip()
            clock.tick(60)

    def lancer_partie(self, joueur1, joueur2):
        jeu = self.jeu
        joueurs = {1: joueur1, 2: joueur2}
        jeu.reinitialiser()
        while not jeu.est_termine():
            self.afficher()
            pygame.display.flip()
            coup = joueurs[jeu.joueur_courant()].choisir_coup()
            if coup is None:
                return None
            jeu.jouer(coup)
        self.__attendre_fin()
        return jeu.vainqueur()