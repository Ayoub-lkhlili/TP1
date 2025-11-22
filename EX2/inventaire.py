from article import Article

# Instanciation de trois articles
a1 = Article("A001", "Stylo bille", 1.20, 100)
a2 = Article("A002", "Cahier 96 pages", 2.50, 50)
a3 = Article("A003", "Classeur A4", 3.80, 30)

articles = [a1, a2, a3]

# Affichage des articles
for art in articles:
    print(art)

# Calcul de la valeur totale de l’inventaire
total = sum(a.valeur_stock() for a in articles)
print(f"Valeur d’inventaire : {total:.2f} €")

# Exemple d’approvisionnement
a1.approvisionner(20)
print(f"Après approvisionnement : {a1}")
