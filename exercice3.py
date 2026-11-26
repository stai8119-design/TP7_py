import copy
import datetime

class ValidationMixin:
    def valider_titre(self, titre: str) -> str:
        if not isinstance(titre, str) or not titre.strip():
            raise ValueError("Le titre est obligatoire et ne doit pas être vide.")
        return titre.strip()
class HistoriqueMixin:
    def __init__(self):
        self._historique: list[dict] = []
    def enregistrer_version(self, ancienne_description: str) -> None:
        copie_desc = copy.deepcopy(ancienne_description)
        self._historique.append({
            "date": datetime.datetime.now(),
            "description": copie_desc,
        })
    def afficher_historique(self) -> None:
        if not self._historique:
            print("Aucun historique disponible.")
            return
        print("Historique des descriptions :")
        for idx, entree in enumerate(self._historique, start=1):
            date_str = entree["date"].strftime("%Y-%m-%d %H:%M:%S")
            print(f"  {idx}. [{date_str}] {entree['description']}")
class JournalisationMixin:
    def journaliser(self, message: str) -> None:
        maintenant = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        print(f"[Journal - {maintenant}] {message}")
class Tache(ValidationMixin, HistoriqueMixin, JournalisationMixin):
    def __init__(self, titre: str, description: str):
        HistoriqueMixin.__init__(self)
        self.titre = self.valider_titre(titre)
        self.description = copy.deepcopy(description)
        self.date_creation = datetime.datetime.now()
        self.journaliser(f"Création de la tâche '{self.titre}'.")
    def mettre_a_jour(self, nouvelle_description: str) -> None:
        self.titre = self.valider_titre(self.titre)
        self.enregistrer_version(self.description)
        self.description = copy.deepcopy(nouvelle_description)
        self.journaliser(f"Mise à jour de la tâche '{self.titre}'.")
if __name__ == "__main__":
    tache = Tache("Préparer le rapport", "Première version du brouillon.")
    tache.mettre_a_jour("Ajout des graphiques et des résultats.")
    tache.mettre_a_jour("Version finale prête pour relecture.")

    print("\nDescription actuelle :", tache.description)
    tache.afficher_historique()