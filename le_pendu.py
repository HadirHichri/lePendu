import random

# --- Liste de mots thématiques (pour changer des mots habituels) ---
MOTS_A_DEVINER = [
    "PYTHON",
   "MONTAGNE",
    "FORET",
    "EAU",
    "VOYAGE",
    "AVENTURE",
    "EXPLORATEUR",
    "CAMPING",
    "DESERT",
]

# --- Configuration du jeu ---
MAX_ERREURS = 7 # Nombre maximum d'erreurs permises

def choisir_mot_aleatoire():
    """Sélectionne un mot au hasard dans la liste."""
    mot = random.choice(MOTS_A_DEVINER)
    return mot.upper()

def afficher_etat_du_jeu(mot_cache, lettres_devinees, erreurs_restantes):
    """Affiche le mot avec les lettres devinées et l'état du Pendu."""
    
    # Construction du mot affiché (remplace les lettres non devinées par des tirets)
    mot_affiche = ""
    for lettre in mot_cache:
        if lettre in lettres_devinees:
            mot_affiche += lettre + " "
        else:
            mot_affiche += "_ "
    
    print("\n" + "="*40)
    print("🔪 JEU DU PENDU (The Hangman Game)")
    print("="*40)
    print(f"Mot à deviner : {mot_affiche}")
    print(f"Erreurs restantes : {erreurs_restantes} / {MAX_ERREURS}")
    print(f"Lettres déjà essayées : {', '.join(sorted(lettres_devinees))}")
    print("-" * 40)

def jouer_pendu():
    """Fonction principale du jeu."""
    
    mot_a_trouver = choisir_mot_aleatoire()
    lettres_devinees = set() 
    erreurs = 0

    print("Bienvenue dans Le Pendu ! Tentez de deviner le mot secret.")
    print(f"Vous avez {MAX_ERREURS} chances pour trouver la bonne réponse.")

    # Boucle de jeu principale
    while erreurs < MAX_ERREURS:
        # Affichage
        erreurs_restantes = MAX_ERREURS - erreurs
        afficher_etat_du_jeu(mot_a_trouver, lettres_devinees, erreurs_restantes)

        # Vérification de victoire
        mot_complet = all(lettre in lettres_devinees for lettre in mot_a_trouver)
        if mot_complet:
            print(f"\n🎉 FÉLICITATIONS ! Vous avez trouvé le mot: {mot_a_trouver}")
            break

        # Saisie du joueur
        tentative = input("Entrez une lettre ou le mot complet : ").upper().strip()

        # 1. Vérification de la saisie (doit être alphabétique)
        if not tentative or not tentative.isalpha():
            print("❌ Entrée non valide. Veuillez entrer une lettre ou un mot.")
            continue
        
        # 2. Vérification si déjà essayé (pour une seule lettre)
        if len(tentative) == 1 and tentative in lettres_devinees:
            print("⚠️ Cette lettre a déjà été proposée!")
            continue

        # 3. Traitement de la proposition (Mot complet)
        if len(tentative) > 1:
            if tentative == mot_a_trouver:
                print(f"\n🎉 VICTOIRE ! Le mot était bien: {mot_a_trouver}!")
                return # Fin du jeu
            else:
                erreurs += 2  # Pénalité
                print(f"❌ FAUX ! Ce n'est pas le mot. Vous perdez 2 tentatives!")
        
        # 4. Traitement de la proposition (Une seule lettre)
        elif len(tentative) == 1:
            lettres_devinees.add(tentative)
            
            if tentative in mot_a_trouver:
                print("✅ BIEN JOUÉ ! La lettre est correcte.")
            else:
                erreurs += 1
                print("❌ ERREUR ! Cette lettre n'est pas dans le mot.")


    # Fin de jeu (si les erreurs maximales sont atteintes)
    if erreurs >= MAX_ERREURS:
        afficher_etat_du_jeu(mot_a_trouver, lettres_devinees, 0)
        print("\n💀 PARTIE TERMINÉE ! Le Pendu a gagné.")
        print(f"Le mot à trouver était: {mot_a_trouver}")

# --- Démarrage ---
if __name__ == "__main__":
    jouer_pendu()