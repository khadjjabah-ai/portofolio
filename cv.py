import streamlit as cv

cv.title("Portfolio professionnel")

cv.title("Profil")

cv.write(" Géographe et Technicien supérieur en géomatique passionné par l'analyse et la gestion des données géospatiales")

cv.subheader("Formation")
cv.warning("Licence en Géographie")
cv.write(" Etablissement : Université Cheikh Anta Diop de Dakar ")
cv.write("Année : 2025-2026")

cv.success("Technicien supérieur en Géomatique")
cv.write("Etablissement : Centre D'entrepreunariat  et  de Développement Technique ")
cv.write("Année : 2026-2027")
cv.subheader("Compétences")
cv.warning("SIG et Cartographie")
cv.write("-Confection de cartes thématique")
cv.write("-Hiérarchisation des reseaux routiers ")
cv.write("-Manipulatiom de données administratives")
cv.write("-Numérisation")

cv.success("Programmation:")
cv.write("-Development d'outils avec python")
cv.write("-Automatisation de calculs")
cv.write("-Création d'interfaces(streamlit)")

cv.error("Topographie:")
cv.write("-Calculs de gisement")
cv.write("-Dessin technique sur Autocad")


cv.subheader("Compétences informatiques:")

cv.write("- Microsoft Office: Word,Excel,Power Point...")

cv.write("- Maintenance Ordinateur")


cv.subheader("BACCALAURÉAT")

cv.write("SÉRIE: l2")
cv.write("Mention: Bien")


with cv.sidebar:
    cv.title("IBRAHIMA BAH")
    cv.write("NÉ le 08/07/2004 à Keur Massar")
    cv.title(" Technicien supérieur en Géomatique")
    cv.write("ADRESSE: Dakar,Senegal")
    cv.write("Tel: +221 77 326 15 59")
    cv.write("Mail: 08ibou2004@gmail.com")
    

    




