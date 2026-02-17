from textblob import TextBlob
import os

# PROJET #8 : ANALYSEUR DE SENTIMENTS (IA) 🧠🤖
# -------------------------------------------

def analyser_sentiments():
    print("--- Demarrage du moteur d'analyse IA ---")
    
    # Chemin vers le fichier genere par le Scraper (Projet #7)
    fichier_entree = "../web-scraper-python/derniers_titres.txt" # On pointe vers le dossier du scraper
    
    # Liste de secours si le scraper n'a pas encore tourne
    headlines = [
        "New breakthrough in Quantum Computing",
        "Major security breach affects millions of users",
        "Apple announces new dynamic workspace features",
        "Stock market crashes after inflation report",
        "Open-source community releases stunning new UI library",
        "Tech layoffs continue in 2026",
        "SpaceX successfully lands Starship on Mars"
    ]

    # Tentative d'ouverture du fichier reel du scraper
    if os.path.exists(fichier_entree):
        print(f"[Info] Lecture des donnees reelles depuis {fichier_entree}")
        with open(fichier_entree, "r", encoding="utf-8") as f:
            # On ignore l'en-tete et les lignes vides
            headlines = [line.strip().split(". ", 1)[-1] for line in f if ". " in line]
    else:
        print("[Info] Fichier scraper non trouve. Utilisation des donnees de test.")

    # Analyse
    scores = {"Positif": 0, "Neutre": 0, "Negatif": 0}
    rapport = []

    print("\n--- Resultats de l'Analyse Emotionnelle ---\n")

    for i, text in enumerate(headlines, 1):
        # 1. Traitement IA avec TextBlob
        analyse = TextBlob(text)
        polarite = analyse.sentiment.polarity # Score entre -1 et 1
        
        # 2. Classification simple
        if polarite > 0.1:
            sentiment = "😊 Positif"
            scores["Positif"] += 1
        elif polarite < -0.1:
            sentiment = "😟 Negatif"
            scores["Negatif"] += 1
        else:
            sentiment = "😐 Neutre"
            scores["Neutre"] += 1
            
        print(f"{i}. [{sentiment}] {text}")
        rapport.append(f"{i}. [{sentiment}] {text} (Polarite: {polarite:.2f})")

    # 3. Resume Global
    total = len(headlines)
    print("\n--- Bilan de l'Humeur Tech ---")
    print(f"Total analyse : {total}")
    print(f"😊 Positif : {scores['Positif']} ({scores['Positif']/total*100:.1f}%)")
    print(f"😐 Neutre  : {scores['Neutre']} ({scores['Neutre']/total*100:.1f}%)")
    print(f"😟 Negatif : {scores['Negatif']} ({scores['Negatif']/total*100:.1f}%)")

    # Saucegarde du rapport
    with open("rapport_humeur_ia.txt", "w", encoding="utf-8") as f:
        f.write("=== RAPPORT D'ANALYSE DE SENTIMENTS IA ===\n\n")
        f.write("\n".join(rapport))
        f.write(f"\n\nBilan : {scores['Positif']} Positifs, {scores['Neutre']} Neutres, {scores['Negatif']} Negatifs.")

    print("\n[Succes] Rapport d'intelligence artificielle enregistre !")

if __name__ == "__main__":
    analyser_sentiments()
