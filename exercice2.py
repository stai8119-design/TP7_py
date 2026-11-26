import csv
from datetime import datetime
import io
import json

class Horodatable:
    def horodatage(self) -> str:
        return datetime.now().isoformat(timespec="seconds")
class Journalisable:
    def journaliser(self, message: str) -> None:
        print(f"[Journal] {datetime.now()}: {message}")
class Historisable:
    def __init__(self):
        self.historique: list[tuple[datetime, dict]] = []

    def enregistrer_etat(self) -> None:
        etat = {k: v for k, v in self.__dict__.items() if k != "historique"}
        self.historique.append((datetime.now(), etat.copy()))

class Serializable:
    def to_json(self) -> str:
        donnees = {k: v for k, v in self.__dict__.items() if k != "historique"}
        return json.dumps(donnees, ensure_ascii=False)
    @classmethod
    def from_json(cls, json_str: str):
        data = json.loads(json_str)
        return cls(**data)
class ExportableCSV:
    def to_csv(self) -> str:
        donnees = {k: v for k, v in self.__dict__.items() if k != "historique"}
        tampon = io.StringIO()
        writer = csv.DictWriter(tampon, fieldnames=list(donnees.keys()))
        writer.writeheader()
        writer.writerow(donnees)
        return tampon.getvalue().strip()

class Contrat(Serializable, Historisable, Journalisable, Horodatable, ExportableCSV):
    def __init__(self, id: int, description: str):
        Historisable.__init__(self)
        self.id = id
        self.description = description
    def modifier(self, nouvelle_desc: str) -> None:
        self.journaliser(f"Modification du contrat {self.id} ({self.horodatage()})")
        self.enregistrer_etat()
        self.description = nouvelle_desc

class Commande(Serializable, Journalisable, ExportableCSV):
    def __init__(self, id: int, client: str, montant: float):
        self.id = id
        self.client = client
        self.montant = montant
if __name__ == "__main__":
    c = Contrat(1, "Initial")
    c.modifier("Révisé")
    print(c.to_json())
    print(c.to_csv())
    print("Nombre d'états enregistrés :", len(c.historique))
    cmd = Commande(101, "Salma", 249.50)
    cmd.journaliser(f"Commande {cmd.id} créée")
    print(cmd.to_json())
    print(cmd.to_csv())