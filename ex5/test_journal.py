
from journal import JournalTaches

# Ouvrir le journal et ajouter des tâches
with JournalTaches("taches_demo.txt") as journal:
    journal.ajouter_tache("Réviser la POO")
    journal.ajouter_tache("Faire le TP 1")

# Vérifier le contenu du fichier
with open("taches_demo.txt", "r", encoding="utf-8") as f:
    print(f.read())
