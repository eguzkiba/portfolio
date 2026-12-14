from modules.aliment import Aliment

class Grille:
    """
    Classe représentant la grille du jeu.
    Attributs :
        largeur (int), hauteur (int)
        aliment (Aliment)
    """

    def __init__(self, largeur: int = 20, hauteur: int = 20):
        """Initialise la grille avec une taille donnée et un aliment"""
        self.largeur = largeur
        self.hauteur = hauteur
        self.aliment = None

    def generer_aliment(self, corps_ver):
        """Crée un nouvel aliment sur la grille"""
        self.aliment = Aliment(self.largeur, self.hauteur, corps_ver)

    def hors_limite(self, position) -> bool:
        """
        Vérifie si une position est en dehors de la grille.
        Retourne True si la position est invalide.
        """
        x, y = position
        return not (0 <= x < self.largeur and 0 <= y < self.hauteur)
