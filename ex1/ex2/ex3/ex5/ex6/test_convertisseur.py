
from convertisseur import Convertisseur

# Conversion de 100 euros en DH
print(Convertisseur.vers_dh(100))

# Modifier le taux de change
Convertisseur.changer_taux(11.0)

# Conversion de 110 DH en euros
print(Convertisseur.depuis_dh(110))

# Création d'une instance
conv = Convertisseur()

# Conversion avec une instance
print(conv.vers_dh(50))
