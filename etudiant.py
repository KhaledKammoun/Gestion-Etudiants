class Etudiant:
    def __init__(self, matricule, nom, prenom):
        self.matricule = matricule
        self.nom = nom
        self.prenom = prenom

    def afficher(self):
        print(f"{self.matricule} - {self.nom} {self.prenom}")
        
        
etudiants = []


def ajouter_etudiant(matricule, nom, prenom):
    e = Etudiant(matricule, nom, prenom)
    etudiants.append(e)
    return e