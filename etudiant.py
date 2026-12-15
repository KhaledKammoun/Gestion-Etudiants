class Etudiant:
    def __init__(self, matricule, nom, prenom):
        self.matricule = matricule
        self.nom = nom
        self.prenom = prenom

    def afficher(self):
        print(f"{self.matricule} - {self.nom} {self.prenom}")
        
        
etudiants = []



# Ajouter des fonctions pour gérer les étudiants
def ajouter_etudiant(matricule, nom, prenom):
    e = Etudiant(matricule, nom, prenom)
    etudiants.append(e)
    return e

def supprimer_etudiant(matricule):
    for e in etudiants:
        if e.matricule == matricule:
            etudiants.remove(e)
            return True
    return False

def afficher_etudiants():
    for e in etudiants:
        e.afficher()
        
def rechercher_etudiant(matricule):
    for e in etudiants:
        if e.matricule == matricule:
            return e
    return None