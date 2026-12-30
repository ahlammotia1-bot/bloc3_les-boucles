hauteur = int(input("Hauteur de Sapin : "))
for ligne in range(1, hauteur + 1):
    espaces = hauteur - ligne
    etoiles = 2 * ligne - 1
    print(" " * espaces + "*" * etoiles)
    

