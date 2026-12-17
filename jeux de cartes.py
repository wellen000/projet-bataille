
import random
import tkinter as tk


# ==========================================
# CLASSE CARTE
# ==========================================

class Carte:

    def __init__(self, couleur, valeur):
        self.couleur = couleur
        self.valeur = valeur

    def afficher(self):
        noms = {1: "A", 11: "V", 12: "D", 13: "R"}
        return noms.get(self.valeur, str(self.valeur))

    def symbole(self):
        symboles = {
            "coeur": "♥",
            "carreau": "♦",
            "trefle": "♣",
            "pique": "♠"
        }
        return symboles[self.couleur]

    def force(self):
        if self.valeur == 1:
            return 14
        return self.valeur


# ==========================================
# CLASSE PAQUET
# ==========================================

class Paquet:

    def __init__(self):
        self.cartes = []

        couleurs = ["coeur", "carreau", "trefle", "pique"]

        for couleur in couleurs:
            for valeur in range(1, 14):
                self.cartes.append(Carte(couleur, valeur))

    def melanger(self):
        random.shuffle(self.cartes)

    def distribuer(self):
        return self.cartes[:26], self.cartes[26:]


# ==========================================
# CLASSE JOUEUR
# ==========================================

class Joueur:

    def __init__(self, nom, cartes):
        self.nom = nom
        self.cartes = cartes

    def jouer_carte(self):
        return self.cartes.pop(0)

    def ajouter_cartes(self, cartes):
        self.cartes.extend(cartes)


# ==========================================
# CLASSE PARTIE
# ==========================================

class Partie:

    def __init__(self):

        paquet = Paquet()
        paquet.melanger()

        cartes1, cartes2 = paquet.distribuer()

        self.joueur1 = Joueur("Joueur 1", cartes1)
        self.joueur2 = Joueur("Joueur 2", cartes2)

        self.tour = 0
        self.cartes_en_jeu = []
        self.match_nul = False

    def jouer_tour(self):

        self.tour += 1

        carte1 = self.joueur1.jouer_carte()
        carte2 = self.joueur2.jouer_carte()

        self.cartes_en_jeu.extend([carte1, carte2])

        if carte1.force() > carte2.force():
            gagnant = self.joueur1

        elif carte2.force() > carte1.force():
            gagnant = self.joueur2

        else:

            # Gestion de la bataille
            n1 = len(self.joueur1.cartes)
            n2 = len(self.joueur2.cartes)

            if n1 >= 2 and n2 >= 2:

                self.cartes_en_jeu.append(
                    self.joueur1.jouer_carte()
                )

                self.cartes_en_jeu.append(
                    self.joueur2.jouer_carte()
                )

                return carte1, carte2, "BATAILLE ! Rejouez."

            elif n1 > n2:
                gagnant = self.joueur1

            elif n2 > n1:
                gagnant = self.joueur2

            else:
                self.match_nul = True
                return carte1, carte2, "Match nul !"

        gagnant.ajouter_cartes(self.cartes_en_jeu)
        self.cartes_en_jeu = []

        return carte1, carte2, gagnant.nom + " gagne le tour !"

    def fin_partie(self):

        return (
            self.match_nul
            or not self.joueur1.cartes
            or not self.joueur2.cartes
        )


# ==========================================
# CLASSE INTERFACE GRAPHIQUE
# ==========================================

class Interface:

    def __init__(self, fenetre):

        self.fenetre = fenetre
        self.fenetre.title("La Bataille - Casino")
        self.fenetre.geometry("850x750")
        self.fenetre.configure(bg="#0f172a")

        self.partie = Partie()

        # Palette de couleurs
        fond = "#0f172a"
        panneau = "#1e293b"
        dore = "#d4af37"
        blanc = "#f8fafc"

        # Symboles decoratifs
        tk.Label(
            fenetre,
            text="♠   ♥   ♣   ♦",
            font=("Arial", 24),
            bg=fond,
            fg=dore
        ).pack(pady=(15, 0))

        # Titre principal
        tk.Label(
            fenetre,
            text="LA BATAILLE",
            font=("Arial", 36, "bold"),
            bg=fond,
            fg=blanc
        ).pack()

        # Compteur de tours
        self.label_tour = tk.Label(
            fenetre,
            text="TOUR 00",
            font=("Arial", 13),
            bg=fond,
            fg="#94a3b8"
        )
        self.label_tour.pack(pady=10)

        # Zone des joueurs
        zone = tk.Frame(fenetre, bg=fond)
        zone.pack(pady=10)

        # Panneau du joueur 1
        gauche = tk.Frame(
            zone,
            bg=panneau,
            padx=35,
            pady=15
        )
        gauche.grid(row=0, column=0, padx=15)

        # Panneau du joueur 2
        droite = tk.Frame(
            zone,
            bg=panneau,
            padx=35,
            pady=15
        )
        droite.grid(row=0, column=1, padx=15)

        # Noms des joueurs
        tk.Label(
            gauche,
            text="JOUEUR 1",
            font=("Arial", 18, "bold"),
            bg=panneau,
            fg=blanc
        ).pack(pady=10)

        tk.Label(
            droite,
            text="JOUEUR 2",
            font=("Arial", 18, "bold"),
            bg=panneau,
            fg=blanc
        ).pack(pady=10)

        # Carte du joueur 1
        self.carte1 = tk.Label(
            gauche,
            text="?",
            font=("Arial", 40, "bold"),
            bg=blanc,
            fg=fond,
            width=5,
            height=3,
            bd=0
        )
        self.carte1.pack(pady=10)

        # Carte du joueur 2
        self.carte2 = tk.Label(
            droite,
            text="?",
            font=("Arial", 40, "bold"),
            bg=blanc,
            fg=fond,
            width=5,
            height=3,
            bd=0
        )
        self.carte2.pack(pady=10)

        # Compteur du joueur 1
        self.score1 = tk.Label(
            gauche,
            text="26",
            font=("Arial", 26, "bold"),
            bg=panneau,
            fg=dore
        )
        self.score1.pack()

        # Compteur du joueur 2
        self.score2 = tk.Label(
            droite,
            text="26",
            font=("Arial", 26, "bold"),
            bg=panneau,
            fg=dore
        )
        self.score2.pack()

        for cadre in [gauche, droite]:

            tk.Label(
                cadre,
                text="Cartes restantes",
                font=("Arial", 11),
                bg=panneau,
                fg="#94a3b8"
            ).pack()

        # Nombre de cartes mises en jeu
        self.pot = tk.Label(
            fenetre,
            text="Cartes en jeu : 0",
            font=("Arial", 12),
            bg=fond,
            fg="#94a3b8"
        )
        self.pot.pack()

        # Message du resultat
        self.message = tk.Label(
            fenetre,
            text="Prêt à jouer ?",
            font=("Arial", 20, "bold"),
            bg=fond,
            fg="#4ade80"
        )
        self.message.pack(pady=10)

        # Bouton principal
        self.bouton = tk.Button(
            fenetre,
            text="▶  JOUER UN TOUR",
            font=("Arial", 16, "bold"),
            bg=dore,
            fg=fond,
            activebackground="#f5d76e",
            relief="flat",
            cursor="hand2",
            width=30,
            pady=10,
            command=self.jouer
        )
        self.bouton.pack(pady=5)

        # Zone des boutons secondaires
        boutons = tk.Frame(fenetre, bg=fond)
        boutons.pack(pady=10)

        # Bouton nouvelle partie
        tk.Button(
            boutons,
            text="↻ Nouvelle partie",
            font=("Arial", 12),
            bg="#334155",
            fg=blanc,
            activebackground="#475569",
            activeforeground=blanc,
            relief="flat",
            cursor="hand2",
            width=18,
            pady=8,
            command=self.recommencer
        ).grid(row=0, column=0, padx=5)

        # Bouton quitter
        tk.Button(
            boutons,
            text="Quitter",
            font=("Arial", 12),
            bg="#7f1d1d",
            fg=blanc,
            activebackground="#991b1b",
            activeforeground=blanc,
            relief="flat",
            cursor="hand2",
            width=18,
            pady=8,
            command=fenetre.destroy
        ).grid(row=0, column=1, padx=5)

    # Affichage graphique des cartes
    def afficher_carte(self, label, carte):

        if carte.couleur in ["coeur", "carreau"]:
            couleur = "#dc2626"
        else:
            couleur = "#0f172a"

        label.config(
            text=carte.afficher() + "\n" + carte.symbole(),
            fg=couleur
        )

    # Jouer un tour
    def jouer(self):

        if self.partie.fin_partie():
            return

        carte1, carte2, resultat = self.partie.jouer_tour()

        self.afficher_carte(self.carte1, carte1)
        self.afficher_carte(self.carte2, carte2)

        n1 = len(self.partie.joueur1.cartes)
        n2 = len(self.partie.joueur2.cartes)

        self.score1.config(text=str(n1))
        self.score2.config(text=str(n2))

        self.pot.config(
            text="Cartes en jeu : " +
            str(len(self.partie.cartes_en_jeu))
        )

        self.label_tour.config(
            text="TOUR " + str(self.partie.tour).zfill(2)
        )

        self.message.config(
            text=resultat,
            fg="#4ade80"
        )

        # Message orange pendant une bataille
        if "BATAILLE" in resultat:

            self.message.config(fg="#fbbf24")

        # Detection de la fin de partie
        if self.partie.fin_partie():

            if self.partie.match_nul:
                texte = "MATCH NUL !"

            elif n1 > n2:
                texte = "JOUEUR 1 A GAGNÉ !"

            elif n2 > n1:
                texte = "JOUEUR 2 A GAGNÉ !"

            else:
                texte = "MATCH NUL !"

            self.message.config(
                text=texte,
                fg="#d4af37"
            )

            self.bouton.config(state="disabled")

        # Securite contre les parties interminables
        elif self.partie.tour >= 10000:

            self.message.config(
                text="Partie arrêtée : limite de tours.",
                fg="#fbbf24"
            )

            self.bouton.config(state="disabled")

    # Recommencer une partie
    def recommencer(self):

        self.partie = Partie()

        self.carte1.config(text="?", fg="#0f172a")
        self.carte2.config(text="?", fg="#0f172a")

        self.score1.config(text="26")
        self.score2.config(text="26")

        self.pot.config(text="Cartes en jeu : 0")

        self.label_tour.config(text="TOUR 00")

        self.message.config(
            text="Prêt à jouer ?",
            fg="#4ade80"
        )

        self.bouton.config(state="normal")


# ==========================================
# LANCEMENT DU PROGRAMME
# ==========================================

if __name__ == "__main__":

    fenetre = tk.Tk()
    application = Interface(fenetre)
    fenetre.mainloop()
