from etudiant import Etudiant
from note import Note


def afficher_message():
    print("Bienvenue")


afficher_message()
e = Etudiant(1, "Ben Ali", "Sami")
e.afficher()
n = Note("DevOps", 15)
n.afficher()