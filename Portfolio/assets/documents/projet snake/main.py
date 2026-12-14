"""
Jeu Worm minimaliste en Python.
Utilisation :
- Les touches : z (haut), s (bas), q (gauche), d (droite)
- Manger l’aliment pour grandir
- Collision avec soi-même ou les murs = fin de partie
"""

import os
import time
from modules.ver import Ver
from modules.grille import Grille

def afficher(grille, ver):
    """Affiche la grille, le ver et l’aliment dans la console"""
    os.system("cls")  # nettoyage écran
    for y in range(grille.hauteur):
        ligne = ""
        for x in range(grille.largeur):
            if (x, y) == ver.get_tete():
                ligne += "O"  # tête
            elif (x, y) in list(ver.position)[1:]:
                ligne += "o"  # corps
            elif grille.aliment and (x, y) == grille.aliment.position:
                ligne += "*"  # aliment
            else:
                ligne += "."
        print(ligne)
    print("\nTouches: z=haut, s=bas, q=gauche, d=droite")

def jouer():
    """Boucle principale du jeu"""
    ver = Ver(5, 5)
    grille = Grille(20, 15)
    grille.generer_aliment(ver.position)

    vivant = True
    while vivant:
        afficher(grille, ver)

        #saisie joueur
        direction = input("Déplacement : ").lower().strip()
        if direction == "z":
            ver.changer_direction("haut")
        elif direction == "s":
            ver.changer_direction("bas")
        elif direction == "q":
            ver.changer_direction("gauche")
        elif direction == "d":
            ver.changer_direction("droite")

        #manger avant d’avancer
        a_mange = (ver.get_tete() == grille.aliment.position)

        #avancer le ver (grandit si a_mange=True)
        ver.avancer(a_mange)

        #collisions
        if grille.hors_limite(ver.get_tete()) or ver.collision_corps():
            vivant = False
            print("💀 Game Over !")
            break

        #si on a mangé, générer un nouvel aliment
        if a_mange:
            grille.generer_aliment(ver.position)

        time.sleep(0.1)

if __name__ == "__main__":
    jouer()
