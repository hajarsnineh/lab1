
import gc
from ressource import Ressource

# Création de l'objet
r = Ressource("Fichier de données")

# Utilisation de l'objet
r.utiliser()

# Suppression explicite
del r

# Forcer le garbage collector
gc.collect()
