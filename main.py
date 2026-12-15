from etudiant import Etudiant
from note import Note


def afficher_message():
    print("Bienvenue dans la gestion des étudiants")

if __name__ == "__main__":
    afficher_message()
    e = Etudiant(1, "Ben Ali", "Sami")
    e.afficher()
    n = Note("DevOps", 15)
    n.afficher()
