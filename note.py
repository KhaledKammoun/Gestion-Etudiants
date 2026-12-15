class Note:
    def __init__(self, matiere, valeur):
        self.matiere = matiere
        self.valeur = valeur

    def afficher(self):
        print(f"{self.matiere} : {self.valeur}/20")
        
notes = []


def ajouter_note(matiere, valeur):
    note = Note(matiere, valeur)
    notes.append(note)
    return note