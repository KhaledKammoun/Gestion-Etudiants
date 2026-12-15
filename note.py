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

def calculer_moyenne():
    if len(notes) == 0:
        return 0
    total = sum(n.valeur for n in notes)
    return total / len(notes)

def afficher_notes():
    for n in notes:
        n.afficher()