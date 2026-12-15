class Etudiant:
    def __init__(self, matricule, nom, prenom):
        self.matricule = matricule
        self.nom = nom
        self.prenom = prenom

    def afficher(self):
        print(f"{self.matricule} - {self.nom} {self.prenom}")