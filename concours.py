from gloutonne import gloutonne
from manic_minelayers import ManicMinelayers
from mcts import mcts
from min_max import minMax
from stupid_bot import stupidBot

NB_PARTIES = 100
PROFONDEUR_MINMAX = 4
ITERATIONS_MCTS = 1000

NOMS = ["stupidBot", "gloutonne", "minMax 1", "minMax 2", "mcts"]

def creer_joueur(nom, jeu, numero):
    if nom == "stupidBot":
        return stupidBot(jeu, numero)
    if nom == "gloutonne":
        return gloutonne(jeu, numero)
    if nom == "minMax 1":
        return minMax(jeu, numero, PROFONDEUR_MINMAX, heuristique=1)
    if nom == "minMax 2":
        return minMax(jeu, numero, PROFONDEUR_MINMAX, heuristique=2)
    if nom == "mcts":
        return mcts(jeu, numero, iterations_max=ITERATIONS_MCTS)

def jouer_parties(premier, second):
    jeu = ManicMinelayers()
    joueur1 = creer_joueur(premier, jeu, 1)
    joueur2 = creer_joueur(second, jeu, 2)
    victoires_premier = 0
    victoires_second = 0
    nuls = 0
    for _ in range(NB_PARTIES):
        gagnant = jeu.lancer_partie(joueur1, joueur2)
        if gagnant == 1:
            victoires_premier += 1
        elif gagnant == 2:
            victoires_second += 1
        else:
            nuls += 1
    return victoires_premier, victoires_second, nuls

if __name__ == "__main__":
    victoires_joueur1 = 0
    parties_jouees = 0

    for i in range(len(NOMS)):
        for j in range(i + 1, len(NOMS)):
            a = NOMS[i]
            b = NOMS[j]
            print(f"{a} contre {b} ({NB_PARTIES} parties dans chaque sens)")

            va1, vb1, n1 = jouer_parties(a, b)
            print(f"  {a} commence : {a} {va1} - {b} {vb1} - nuls {n1}")
            vb2, va2, n2 = jouer_parties(b, a)
            print(f"  {b} commence : {b} {vb2} - {a} {va2} - nuls {n2}")

            print(f"  Total : {a} {va1 + va2} - {b} {vb1 + vb2} - nuls {n1 + n2}")
            print()

            victoires_joueur1 += va1 + vb2
            parties_jouees += 2 * NB_PARTIES

    pourcentage = 100 * victoires_joueur1 / parties_jouees
    print(f"Le joueur qui commence gagne {victoires_joueur1} parties sur {parties_jouees} ({pourcentage:.0f} %)")