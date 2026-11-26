from abc import ABC, abstractmethod
from datetime import datetime
import json

class Horodatable:
    def horodatage(self):
        print(f"[LOG] Action à {datetime.now()}")
class Validable:
    def valider(self):
        if not getattr(self, "titre", None):
            raise ValueError("Titre manquant")
        print("Validation OK")
class Serializable:
    def to_json(self) -> str:
        donnees = {
            cle: valeur
            for cle, valeur in self.__dict__.items()
            if not cle.startswith("_")
        }
        return json.dumps(donnees, ensure_ascii=False, indent=2)
class Historisable:
    def enregistrer_action(self, action: str) -> None:
        if not hasattr(self, "_historique"):
            self._historique = []
        self._historique.append(f"{datetime.now().isoformat()} - {action}")

    def afficher_historique(self) -> None:
        historique = getattr(self, "_historique", [])
        for ligne in historique:
            print(f"[HIST] {ligne}")
class ExportableContrat(ABC):
    @abstractmethod
    def resume(self) -> str:
        pass
class Document(Horodatable, Validable, Serializable, Historisable, ExportableContrat):
    def __init__(self, titre: str, contenu: str):
        self.titre = titre
        self.contenu = contenu
    def resume(self) -> str:
        return f"{self.titre} ({len(self.contenu)} caractères)"
    def sauvegarder(self) -> None:
        self.horodatage()
        self.valider()
        self.enregistrer_action("sauvegarde du document")
        print(f"Document '{self.titre}' sauvegardé.")
if __name__ == "__main__":
    doc = Document("Rapport", "Contenu important")
    doc.sauvegarder()
    print("Résumé :", doc.resume())
    print("JSON :")
    print(doc.to_json())
    doc.afficher_historique()