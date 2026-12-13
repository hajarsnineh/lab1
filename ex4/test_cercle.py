
from cercle import Cercle

# Création d'un cercle
c = Cercle(5.0)

# Afficher l'aire
print(c.aire())

# Afficher le périmètre
print(c.perimetre())

# Afficher le cercle
print(c)

# Tester la validation
try:
    c.rayon = -10
except ValueError as e:
    print(f"Erreur interceptée : {e}")
