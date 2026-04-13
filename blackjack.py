#-----------------------------------------
#             IMPORTATIONS
#-----------------------------------------
import random
import os
from colorama import init,Fore, Style
import time
import json
init(autoreset=True)
#----------------------------------------
#              Sous-programme
# -------------------------------------
# initialisation des cartes
valeur= ["2","3","4","5","6","7","8","9","10","V","D","R","AS"]
couleur=["♠️","♥️","♦️","♣️"]
#liste de joueurs
def creer_joueurs():
    nb_joueurs=""
    while not (nb_joueurs.isnumeric() and 1<=int(nb_joueurs)<=5):
        nb_joueurs=input("Entrer le nombre de joueurs entre 1 et 5 :")
        if not nb_joueurs.isnumeric():
            print("veuillez entrer un nombre !")
        elif int(nb_joueurs)<1 or int(nb_joueurs)>5:
            print("veuillez entrer un nombre entre 1 et 5 ")

    nb_joueurs=int(nb_joueurs)




    joueurs = [{"nom":"" , "nature": "", "main": [],"solde":1000, "mise": 0,"strategie":""},
            {"nom":"","nature": "", "main": [],"solde":1000, "mise": 0, "strategie":""},
            {"nom":"","nature": "", "main": [],"solde":1000, "mise": 0, "strategie":""},
            {"nom":"","nature": "", "main": [],"solde":1000, "mise": 0, "strategie":""},
            {"nom":"","nature": "", "main": [],"solde":1000, "mise": 0, "strategie":""}]
    for i in range(nb_joueurs):
        print(f"\n ----Joueur {i+1}-----")
        nom=input("Nom: ")
        if nom=="":
            nom=f"joueur{i+1}"

        nature=input("Le joueur est-il humain(H) ou un robot(R) ?").upper()

        while nature!="H" and nature!="R":
            print("Réponse invalide,Le joueur est-il humain(H) ou un robot(R) ? ")
            nature=input("Le joueur est-il humain(H) ou un robot(R) ?").upper()
        strategie=""
        if nature=="R":
            strategie= input(f"Choix de la stratégie: \n Débutant (1), Intermediaire (2), Avancé (3) ")
            while strategie not in ["1", "2", "3"]:
                print("Choix invalide , réessayez!")
                strategie=input("choisir entre 1,2 ou 3")

        joueurs[i]["nom"]=nom
        joueurs[i]["nature"]=nature
        joueurs[i]["strategie"]=strategie
    joueurs=joueurs[:nb_joueurs]
    return joueurs

# banque
banque= [{"nom":"Banque","main":[]}]

def pause_jeu(joueurs, banque, sabot, etat="en_cours"):
    choix = input(Fore.CYAN + "\nTapez 'pause' pour sauvegarder la partie ou [Entrée] pour continuer : ").lower()

    if choix == "pause":
        # Convertir les tuples en listes pour JSON
        joueurs_json = []
        for j in joueurs:
            j_copy = j.copy()
            j_copy["main"] = [list(c) for c in j_copy["main"]]
            joueurs_json.append(j_copy)

        banque_json = []
        for b in banque:
            b_copy = b.copy()
            b_copy["main"] = [list(c) for c in b_copy["main"]]
            banque_json.append(b_copy)

        sabot_json = [list(c) for c in sabot]

        data = {
            "etat": etat,  # Ajout de l'état du jeu
            "joueurs": joueurs_json,
            "banque": banque_json,
            "sabot": sabot_json
        }

        with open("blackjack_save.json", "w", encoding="utf-8") as f:
            json.dump(data, f, indent=4, ensure_ascii=False)

        print(Fore.YELLOW + "\n✅ Partie sauvegardée avec succès !")
        input(Fore.GREEN + "Appuyez sur [Entrée] pour continuer...")
        print(Style.RESET_ALL)
        time.sleep(0.5)

def charger_sauvegarde():
    if os.path.exists("blackjack_save.json"):
        choix = input("Souhaitez-vous reprendre la dernière partie sauvegardée ? (O/N) : ").upper()
        if choix == "O":
            try:
                with open("blackjack_save.json", "r", encoding="utf-8") as f:
                    data = json.load(f)
                for j in data["joueurs"]:
                    j["main"] = [tuple(c) for c in j["main"]]
                for b in data["banque"]:
                    b["main"] = [tuple(c) for c in b["main"]]
                data["sabot"] = [tuple(c) for c in data["sabot"]]
                print(" Partie chargée avec succès !")
                return data["joueurs"], data["banque"], data["sabot"]
            except (json.JSONDecodeError, KeyError, TypeError) as e:
                print(f" Erreur de chargement ({e}). La sauvegarde semble corrompue.")
        else:
            print(" Nouvelle partie.")
    return None, None, None


#----------------------------------
#                Mises
#----------------------------------




def miser(joueurs):
    print(" ----Mise----")
    for joueur in joueurs:
        print(f"{joueur["nom"]} a {joueur["solde"]} euros")
        if joueur["nature"]=="H":
            mise_valide=False
            while not mise_valide:
                mise = input(f"{joueur["nom"]}, Combien voulez vous miser? ")
                if mise.isdigit():
                    mise=int(mise)
                    if mise<=0 or mise>joueur["solde"] :
                        print(f"veuillez entrer un nombre entre 0 (exclus) et {[joueur["solde"]]}")
                    else:
                        print(f"Mise de {mise} euros")
                        mise_valide=True
                else:
                    print("Veuillez entrer un nombre valide")

        else:   #mise du robot
            if joueur["strategie"] == "1":
                mise=random.randint(10, 50)
            elif joueur["strategie"] == "2":
                mise=random.randint(50,200)
            else:
                mise=random.randint(200,350)

            print(f"{joueur['nom']} (robot) mise {mise} euros")

        joueur["mise"] = mise
        joueur["solde"]= joueur["solde"]-mise  #mise retirée
        main_joueur = joueur["main"]
        time.sleep(1.2)

# creer le sabot
def sabot():
    compteur = 0
    carte=[]
    for i in range(6):
        for c in couleur:
            for v in valeur:
                compteur+=1
                carte.append((c,v))
    random.shuffle(carte)
    return carte
carte = sabot()
print(carte)

# distribution des cartes


def valeur_cartes(carte):
    total=0
    cpt_AS=0
    for c,v in carte:
        if v in ["V","D","R"]:
            total+=10
        elif v == "AS":
            total+=11
            cpt_AS+=1
        else:
            total+= int(v)

    while total>21 and cpt_AS>0:
        total-= 10
        cpt_AS-=1
    return total


def distribution(joueurs,carte):
    main_banque=[]
    time.sleep(1)
    for joueur in joueurs:
        if len(carte)<10:
            print("Le sabot est presque vide, Remélangez! ")
            carte=sabot()
        joueur["main"]=[carte.pop(),carte.pop()]
    for banquier in banque:
        if len(carte) < 10:
            print("Le sabot est presque vide, Remélangez! ")
            carte = sabot()
        banquier["main"]=[carte.pop(),carte.pop()]

    main_banque=banque[0]["main"]
    print("\n Main visible de la banque:",main_banque[0],"main cachée de la banque",["?"])
    time.sleep(1.5)
    print("main des joueurs:")
    for joueur in joueurs:
        print(f"{joueur['nom']} : {joueur['main']}")
        time.sleep(1)
    return joueurs,banque,carte


def afficher_table(joueurs, banque, sabot,montrer_cachee=False):
    os.system("cls" if os.name == "nt" else "clear")

    # --- entête ---
    print(Fore.YELLOW + "=" * 100)
    print(Fore.MAGENTA + Style.BRIGHT + f"{'♣️♦️  TABLE DE BLACKJACK  ♥️♠️':^100}")
    print(Fore.YELLOW + "=" * 100 + "\n")

    # --- banque ---
    main_banque = banque[0]["main"]
    if not montrer_cachee and len(main_banque) >= 2:
        main_visible = f"{main_banque[0][0]}{main_banque[0][1]}  [?]"
    else:
        main_visible = " ".join([f"{c[0]}{c[1]}" for c in main_banque])

    print(Fore.RED + Style.BRIGHT + f"{'--- BANQUIER ---':^100}")
    print(Fore.WHITE + f"{'Main : ' + main_visible:^100}")
    print(Fore.RED + f"{'-' * 25:^100}\n")

    # --- préparation des colonnes ---
    largeur_col = 30  # largeur fixe par joueur

    def color_nom(joueur, i):
        couleurs = [Fore.CYAN, Fore.GREEN, Fore.YELLOW, Fore.MAGENTA, Fore.LIGHTBLUE_EX]
        return couleurs[i % len(couleurs)] + Style.BRIGHT

    def formater_main(main):
        return " ".join([f"{c[0]}{c[1]}" for c in main])

    # --- Création des boîtes pour chaque joueur ---
    boites_joueurs = []

    for i, joueur in enumerate(joueurs):
        couleur_joueur = color_nom(joueur, i)
        nom = f"{joueur['nom']}"
        main = formater_main(joueur["main"])
        mise = f"Mise: {joueur['mise']}€"
        solde = f"Solde: {joueur['solde']}€"

        # Largeur interne de la boîte
        largeur_interne = largeur_col - 4

        # Formater chaque ligne avec la bonne largeur
        ligne_nom = f"{couleur_joueur}{nom:<{largeur_interne}}{Style.RESET_ALL}"
        ligne_main = f"{Fore.WHITE}{main:<{largeur_interne}}{Style.RESET_ALL}"
        ligne_mise = f"{Fore.LIGHTBLACK_EX}{mise:<{largeur_interne}}{Style.RESET_ALL}"
        ligne_solde = f"{Fore.WHITE}{solde:<{largeur_interne}}{Style.RESET_ALL}"

        # Construire la boîte
        ligne_haut = "┌" + "─" * (largeur_col - 2) + "┐"
        ligne_bas = "└" + "─" * (largeur_col - 2) + "┘"

        boite = [
            ligne_haut,
            f"│ {ligne_nom} │",
            f"│ {ligne_main} │",
            f"│ {ligne_mise} │",
            f"│ {ligne_solde} │",
            ligne_bas
        ]

        boites_joueurs.append(boite)

    # --- Affichage des boîtes côte à côte ---
    if boites_joueurs:
        # Trouver le nombre maximum de lignes
        max_lignes = max(len(boite) for boite in boites_joueurs)

        # Afficher ligne par ligne
        for ligne_idx in range(max_lignes):
            ligne_affichage = ""
            for boite in boites_joueurs:
                if ligne_idx < len(boite):
                    ligne_affichage += boite[ligne_idx] + "  "
                else:
                    # Ligne vide si la boîte a moins de lignes
                    ligne_affichage += " " * (largeur_col + 2) + "  "

            print(ligne_affichage.rstrip())

    # --- sabot ---
    print("\n" + Fore.YELLOW + "=" * 100)
    print(Fore.CYAN + Style.BRIGHT + f"Sabot : {len(sabot)} cartes restantes".center(100))
    print(Fore.YELLOW + "=" * 100 + "\n")

    time.sleep(0.3)


def tour_des_bots(main,main_banquier,niveau):
    score=valeur_cartes(main)
    valeur_banque=main_banquier[1]
    banque_faible= valeur_banque in ["1","2","3","4","5","6","7","8","9"]

    choix="R"

    if niveau =="1":
        choix=random.choice(["T","R"])
    elif niveau =="2":
        if score < 12:
            choix="T"
        elif 12<=score<=17 and not banque_faible :
            choix="T"
        else:
            choix="R"
    elif niveau =="3":
        if score<= 8 and len(main)==2:
            choix="D"
        elif score<= 15 and len(main)==2 and main[0][1]== main[1][1]:
            choix="S"
        elif score<12:
            choix="T"
        elif 12<=score<=17 and banque_faible:
            choix="R"
        elif 12<=score<=17 and not banque_faible:
            choix="T"
        else:
            choix="R"
    return choix

def conseil_joueur(main,main_banquier):
    score=valeur_cartes(main)
    valeur_banque=main_banquier[0][1]
    banque_faible= valeur_banque in ["1","2","3","4","5","6","7","8","9"]

    if score>=21:
        return "Conseil: vous ne pouvez plus tirer"

    if score<12:
        return "Conseil: Veuillez Tirer"
    elif 12<=score<=17 and not banque_faible :
        return "Conseil: Veuillez rester"
    elif 12<=score<=17 and banque_faible :
        return "Conseil: Veuillez tirer"
    else:
        return "Conseil: Veuillez rester"

def tour_des_joueurs(joueurs,carte):
    main_banquier= banque[0]["main"]
    carte_AS=valeur[-1]
    valeur_10=["10","V","D","R"]
    for joueur in joueurs:
        sortir_partie=False
        main=joueur["main"]
        while not sortir_partie:
            score = valeur_cartes(main)
            print(f"{joueur['nom']} --> score: {score}")
            if score>21:
                print("Vous ne pouvez plus tirer!")
                sortir_partie=True
                break
            if score==21:
                sortir_partie=True
                break
            if joueur["nature"]=="R":
                choix=tour_des_bots(main,main_banquier,joueur["strategie"])
                print(f"{joueur['nom']} (robot)  choisit: {choix}")
                time.sleep(1.2)
            else:
                print(conseil_joueur(main, main_banquier))
                if len(main)==2 and main[0][1]== main[1][1]:
                    choix=input(f"Voulez vous Tirer (T), rester (R), splitter (S), doubler (D), assurer (ASS) ou abandonner (A)?").upper()
                    while choix not in ["T","R","S","D","ASS","A"]:
                        print("choix invalide - Veuillez réessayer.")
                        choix=input("T,R,S,D,ASS ou A").upper()
                elif len(main)==2:
                    choix=input(f"Voulez vous Tirer (T), rester (R), doubler (D), assurer (ASS) ou abandonner(A)?").upper()
                    while choix not in ["T", "R", "D", "ASS", "A"]:
                        print("choix invalide - Veuillez réessayer.")
                        choix = input("T,R,D,ASS ou A").upper()
                else:
                    choix=input(f"Voulez vous Tirer (T), rester(R) ou abandonner (A)?").upper()
                    while choix not in ["T", "R", "A"]:
                        print("choix invalide - Veuillez réessayer.")
                        choix = input("T, R ou A").upper()
            if choix == "T":
                if len(carte) < 10:
                    print("Le sabot est presque vide, Remélangez! ")
                    carte = sabot()
                main.append(carte.pop())
                score=valeur_cartes(main)
                print("Nouvelle carte:",main[-1], "score:",score)
            elif choix == "R":
                score=valeur_cartes(main)
                print("Vous restez avec ",score,"score!")
                sortir_partie=True
            elif choix == "D" and len(main)==2:
                if len(carte) < 10:
                    print("Le sabot est presque vide, Remélangez! ")
                    carte = sabot()
                joueur["solde"] -= joueur["mise"]
                joueur["mise"] *= 2
                main.append(carte.pop())
                score=valeur_cartes(main)
                print("Vous avez doubler :",main[-1], "score:",score)
                sortir_partie=True
            elif choix == "S" and len(main)==2 and main[0][1]== main[1][1]:
                if len(carte) < 10:
                    print("Le sabot est presque vide, Remélangez! ")
                    carte = sabot()
                print("Vous pouvez diviser votre carte et jouer individuellement ")
                main1=[main[0],carte.pop()]
                main2=[main[1],carte.pop()]
                mise_split=joueur["mise"]
                joueur["solde"]-= mise_split #joueur doit payer la deuxieme mise
                print("Main1",main1)
                print("Main2",main2)
                tour_des_joueurs([{"nom":joueur["nom"],"nature": joueur["nature"], "main": main1,"strategie":joueur["strategie"],"solde": joueur["solde"], "mise": mise_split}],carte)
                tour_des_joueurs([{"nom":joueur["nom"],"nature": joueur["nature"], "main": main2,"strategie":joueur["strategie"],"solde": joueur["solde"], "mise": mise_split}],carte)
                sortir_partie=True
                #jouer avec deux cartes individuellement:
            elif choix == "A":
                score=valeur_cartes(main)
                print("Vous abandonnez la partie avec", score, "score!")
                sortir_partie=True

            elif choix == "ASS":
                if len(main)!=2:
                    print("Vous ne pouvez pas choisir l'assurance veuillez choisir (T),(R) ou (A)")
                elif len(main_banquier)<2 or main_banquier[1][1]!= carte_AS:
                    print("Vous ne pouvez pas choisir l'assurance veuillez choisir (T),(R) ou (A)")
            else:
                if len(carte) < 10:
                    print("Le sabot est presque vide, Remélangez! ")
                    carte = sabot()
                if banque[0]["main"][1][1] in valeur_10:# [1] designe la couleur [1] designe la valeur 10 et la banque a le blackjack
                    print("Vous gagnez le pari d'assurance: vous ne perdez rien!")
                    main.append(carte.pop())
                    score=valeur_cartes(main)
                else:
                    print("Vous avez perdu l'assurance")
                    main.append(carte.pop())
                    score=valeur_cartes(main)








def tour_banque(carte):
    main=banque[0]["main"]
    print("carte cachée :",banque[0]["main"][1])
    score=valeur_cartes(main)
    while score < 17:
        time.sleep(1.2)
        if len(carte) < 10:
            print("Le sabot est presque vide, Remélangez! ")
            carte = sabot()
        main.append(carte.pop())
        score=valeur_cartes(main)
        print("Nouvelle carte:",main[-1],"score:",score)
    print("Score final:",score)
    time.sleep(1.5)
    return score

def comparaison_score(joueurs,banque):
    main_banque = banque[0]["main"]
    score_banque=valeur_cartes(main_banque)
    valeur_10=["10","V","D","R"]
    carte_AS=valeur[-1]
    print("\n" + "=" * 60)
    print(f"{'Nom':<10} | {'Score':<5} | {'Résultat':<25} | {'Solde':<10}")
    print("-" * 60)

    print("score final de la banque:",score_banque)
    time.sleep(1.5)
    for joueur in joueurs:
        mise = joueur["mise"]
        main_joueur = joueur["main"]
        resultat=""
        score_joueur=valeur_cartes(main_joueur)


        if score_joueur>21:
            resultat=("Perdu",score_joueur)
            couleur = Fore.RED

            joueur["solde"]-= mise
        elif (main_joueur[0][1] in valeur_10 and main_joueur[1][1] == carte_AS) or (
                main_joueur[1][1] in valeur_10 and main_joueur[0][1] == carte_AS):
            blackjack_gain = 2.5*mise
            resultat="BlackJack 21!"
            couleur = Fore.YELLOW
            joueur["solde"] += blackjack_gain


        elif score_banque>21 or score_joueur > score_banque:
            resultat=("Gagné",score_joueur)
            couleur = Fore.GREEN

            joueur["solde"]+=2*mise
            print(joueur["nom"],"Votre nouveau solde est a : ", joueur["solde"])


        elif  score_joueur==score_banque:
            print("Vous ne gagnez rien et vous ne perdez rien, votre mise etait de",mise,"euros")
            resultat="Egalité"
            couleur = Fore.YELLOW
            joueur["solde"]+=mise

        else:
            resultat=("Perdu",score_joueur)
            couleur = Fore.RED
            joueur["solde"]-=mise
        print(f"{joueur['nom']:<10} | {score_joueur:<5} | {couleur}{str(resultat):<25}{Style.RESET_ALL} | {joueur['solde']:<10}")
        time.sleep(1.2)
    print("=" * 60+"\n")






#--------------------------------------------
#                Programme Principale
#--------------------------------------------
def jeu_blackjack():
    rejouer = True
    while rejouer:
        joueurs, banque, carte = charger_sauvegarde()
        if joueurs is None:
            banque=[{"nom": "Banque", "main": []}]
            joueurs=creer_joueurs()
            carte=sabot()
        miser(joueurs)
        afficher_table(joueurs, banque, carte,montrer_cachee=False)
        joueurs,banque,carte=distribution(joueurs,carte)
        afficher_table(joueurs,banque,carte,montrer_cachee=False)
        pause_jeu(joueurs,banque,carte)
        tour_des_joueurs(joueurs,carte)
        afficher_table(joueurs,banque,carte,montrer_cachee=False)
        pause_jeu(joueurs,banque,sabot)
        tour_banque(carte)
        afficher_table(joueurs,banque,carte,montrer_cachee=True)
        comparaison_score(joueurs,banque)
        while True:
            decision=input("\n Voulez-vous rejouer ?(OUI/NON)").upper()
            if decision in ["OUI","NON"] :
                break
            print("Veuillez choisir Oui ou NON")

        if decision=="NON":
            print("Merci d'avoir joué!")
            rejouer = False



jeu_blackjack()