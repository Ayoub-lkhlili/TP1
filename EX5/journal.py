from datetime import datetime

class JournalTaches:
    def __enter__(self):
        # ouverture du fichier en mode ajout
        self._f = open("journal.txt", "a", encoding="utf-8")
        return self

    def enregistrer(self, tache: str):
        """Écrit la tâche avec la date-heure ISO."""
        horodatage = datetime.now().isoformat()
        self._f.write(f"{horodatage} — {tache}\n")

    def __exit__(self, exc_type, exc, tb):
        # fermeture du fichier
        self._f.close()

    @classmethod
    def lire(cls):
        """Affiche l’historique en ordre chronologique inverse."""
        try:
            with open("journal.txt", "r", encoding="utf-8") as f:
                lignes = f.readlines()
            for ligne in reversed(lignes):
                print(ligne.strip())
        except FileNotFoundError:
            print("Aucun journal trouvé.")
