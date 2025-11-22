class CompteurPage:
 
    total_visites = 0

    def __init__(self, url: str):
        # Attribut d’instance : propre à chaque objet
        self.url = url
        self.visites_par_page = 0  # compteur individuel
        # Incrémentation du compteur global
        CompteurPage.total_visites += 1

    def afficher_stats(self) -> str:
        return f"Page {self.url} — visites globales : {CompteurPage.total_visites}"

    def enregistrer_lecture(self):
        """Incrémente le compteur individuel de cette page"""
        self.visites_par_page += 1
