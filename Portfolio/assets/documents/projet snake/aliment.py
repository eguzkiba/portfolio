import random

class Aliment:
    """
    Classe représentant un aliment.
    Attributs :
        position (tuple): coordonnées (x, y) de l’aliment
    """

    def __init__(self, largeur: int, hauteur: int, corps_ver):
        """
        Place l’aliment aléatoirement sur la grille.
        On évite de le mettre sur le corps du ver.
        """
        self.position = self.generer_position(largeur, hauteur, corps_ver)

    def generer_position(self, largeur, hauteur, corps_ver):
        """Génère une position aléatoire libre"""
        while True:
            x = random.randint(0, largeur - 1)
            y = random.randint(0, hauteur - 1)
            if (x, y) not in corps_ver:
                return (x, y)
