from collections import deque

class Ver:
    """
    Classe représentant le ver du joueur.
    Attributs :
        position (deque): file de tuples (x, y) représentant le corps du ver
        direction (str): direction actuelle ("haut", "bas", "gauche", "droite")
    """

    def __init__(self, x, y):
        """Initialise le ver avec une tête en (x, y)"""
        self.position = deque([(x, y)])
        self.direction = "droite"

    def changer_direction(self, nouvelle_direction: str):
        """
        Change la direction du ver si elle n'est pas l'opposé direct.
        """
        opposés = {"haut": "bas", "bas": "haut", "gauche": "droite", "droite": "gauche"}
        if nouvelle_direction != opposés.get(self.direction):
            self.direction = nouvelle_direction

    def avancer(self, a_mange: bool = False):
        """
        Fait avancer le ver d'une case.
        Si 'a_mange' est True, on ne supprime pas la queue (le ver grandit).
        """
        x, y = self.position[0]
        if self.direction == "haut":
            nouvelle_tete = (x, y - 1)
        elif self.direction == "bas":
            nouvelle_tete = (x, y + 1)
        elif self.direction == "gauche":
            nouvelle_tete = (x - 1, y)
        else:  # "droite"
            nouvelle_tete = (x + 1, y)

        self.position.appendleft(nouvelle_tete)
        if not a_mange:
            self.position.pop()

    def collision_corps(self) -> bool:
        """
        Vérifie si la tête du ver touche son corps.
        Retourne True si collision.
        """
        return self.position[0] in list(self.position)[1:]

    def get_tete(self):
        """Retourne les coordonnées de la tête du ver"""
        return self.position[0]
