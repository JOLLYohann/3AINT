import pygame

class Jeu:
    def __init__(self, m, n, screen):
        self._m = m
        self._n = n
        self._plateau = [[0] * n for _ in range(m)]  # 0 = vide, 1 = marque
        self._pos1 = (m // 2, 0)          # position joueur 1 (ligne, col)
        self._pos2 = (m // 2, n - 1)      # position joueur 2
        self._tour = 1                    # 1 ou 2 en fonction du joueur
        self.screen = screen
        self.font_small = pygame.font.SysFont(None, 28)
        self.font = pygame.font.SysFont(None, 36)

    def afficher(self):
        m, n = self._m, self._n
        largeur, hauteur = self.screen.get_size()
        marge = min(largeur, hauteur) // 10

        case = min((largeur - 2 * marge) // n, (hauteur - 2 * marge) // m)
        x0 = (largeur - n * case) // 2
        y0 = (hauteur - m * case) // 2

        self.screen.fill((30, 30, 46))

        # Cases marquées (traversées)
        for ligne in range(m):
            for col in range(n):
                if self._plateau[ligne][col] == 1:
                    rect = pygame.Rect(x0 + col * case, y0 + ligne * case, case, case)
                    pygame.draw.rect(self.screen, (80, 80, 100), rect)

        # Grille
        for i in range(m + 1):
            pygame.draw.line(self.screen, (200, 200, 200),
                             (x0, y0 + i * case), (x0 + n * case, y0 + i * case), 2)
        for j in range(n + 1):
            pygame.draw.line(self.screen, (200, 200, 200),
                             (x0 + j * case, y0), (x0 + j * case, y0 + m * case), 2)

        # Pions
        rayon = case // 3
        couleurs = {1: (204, 0, 0), 2: (0, 0, 204)}  # rouge / bleu
        positions = {1: self._pos1, 2: self._pos2}

        for joueur in (1, 2):
            ligne, col = positions[joueur]
            centre = (x0 + col * case + case // 2,
                      y0 + ligne * case + case // 2)
            pygame.draw.circle(self.screen, couleurs[joueur], centre, rayon)
            pygame.draw.circle(self.screen, (255, 255, 255), centre, rayon, 2)

        # Numéros de colonnes
        for c in range(n):
            num = self.font_small.render(str(c + 1), True, (180, 180, 180))
            centre = (x0 + c * case + case // 2, y0 + m * case + 20)
            self.screen.blit(num, num.get_rect(center=centre))

        # Indicateur de tour
        texte = self.font.render(f"Tour: Joueur {self._tour}", True,
                                 couleurs[self._tour])
        self.screen.blit(texte, (10, 10))


# --- Boucle principale ---
if __name__ == "__main__":
    pygame.init()
    ecran = pygame.display.set_mode((900, 500))
    pygame.display.set_caption("3AINT")
    clock = pygame.time.Clock()

    jeu = Jeu(5, 10, ecran)

    continuer = True
    while continuer:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                continuer = False

        jeu.afficher()
        pygame.display.flip()
        clock.tick(60)

    pygame.quit()    