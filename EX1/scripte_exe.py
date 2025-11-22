from compteur_page import CompteurPage

p1 = CompteurPage("https://example.com/")
p2 = CompteurPage("https://example.com/blog")
p3 = CompteurPage("https://example.com/contact")

for p in (p1, p2, p3):
    print(p.afficher_stats())

# Vérification du compteur global
print("Total des visites globales :", CompteurPage.total_visites)

# Extension : tester visites par page
p1.enregistrer_lecture()
p1.enregistrer_lecture()
p2.enregistrer_lecture()

print(f"{p1.url} — visites individuelles : {p1.visites_par_page}")
print(f"{p2.url} — visites individuelles : {p2.visites_par_page}")
print(f"{p3.url} — visites individuelles : {p3.visites_par_page}")
