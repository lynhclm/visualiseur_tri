from tkinter import *
from visualiseur_tri import tri_selection

fenetre = Tk()
fenetre.geometry("600x600")
fenetre.configure(bg="#0a192f")

etapes = []
etape_actuelle = 0
liste_initiale = []

frame_titre = Frame(fenetre, bg="#0a192f")
frame_titre.pack()

titre = Label(frame_titre, text="Visualiseur de tri", fg="white", bg="#0a192f", font=("Arial", 24, "bold"))
titre.pack(pady=(30, 20))

frame_entree = Frame(fenetre, bg="#112542", padx=20, pady=20)
frame_entree.pack(fill="x", padx=80)

label_entree = Label(frame_entree, text="Entrez une liste de nombres :", fg="white", bg="#112542", font=("Arial", 15))
label_entree.pack(pady=(0, 10))

entree = Entry(frame_entree, width=45, font=("Arial", 14), bg="#0f2138", fg="white", insertbackground="white", relief="flat")
entree.pack(ipady=7)


bouton = Button(frame_entree, text="Visualiser l'exécution", command=lambda: programme(), bg="#60a5fa", fg="black", relief="flat", padx=15, pady=8, cursor="hand2")
bouton.pack(pady=(15, 0))

frame_liste = Frame(fenetre,bg="#0a192f")
frame_liste.pack(pady=30)


label_liste = Label(frame_liste, text="—",font=("Arial", 14),fg="#FFFFFF",bg="#0a192f")
label_liste.pack(pady=10)

def programme():
    global etapes, etape_actuelle, liste_initiale
    try:
        liste_initiale = [int(i) for i in entree.get().split(",")]
        etapes = tri_selection(liste_initiale.copy())
        etape_actuelle = 0
        label_liste.config(text=f"{liste_initiale}")
        afficher_etape()
    except ValueError:
        label_liste.config(text="Erreur : veuillez entrer des nombres.")

label_trie=Label(frame_liste,text="-",font=("Arial",14),fg="white",bg="#0a192f")
label_trie.pack(pady=10)

def afficher_etape():
    if etapes:
        label_trie.config(text=f"Étape {etape_actuelle + 1} / {len(etapes)}\n"f"{etapes[etape_actuelle]}")

def precedent():
    global etape_actuelle
    if etape_actuelle > 0:
        etape_actuelle -= 1
        afficher_etape()

def suivant():
    global etape_actuelle
    if etape_actuelle < len(etapes) - 1:
        etape_actuelle += 1
        afficher_etape()

def premier():
    global etape_actuelle
    if etapes:
        etape_actuelle = 0
        afficher_etape()

def dernier():
    global etape_actuelle
    if etapes:
        etape_actuelle = len(etapes) - 1
        afficher_etape()

frame_bouton = Frame(fenetre,bg="#0a192f")
frame_bouton.pack(pady=20)

bouton_premier = Button(
    frame_bouton,
    text="<< Premier",
    command=premier,
    bg="#112542",
    fg="black",
    relief="flat",
    padx=10,
    pady=6
)
bouton_premier.pack(side=LEFT, padx=4)


bouton_precedent = Button(
    frame_bouton,
    text="< Précédent",
    command=precedent,
    bg="#112542",
    fg="black",
    relief="flat",
    padx=10,
    pady=6
)
bouton_precedent.pack(side=LEFT, padx=4)

bouton_suivant = Button(
    frame_bouton,
    text="Suivant >",
    command=suivant,
    bg="#112542",
    fg="black",
    relief="flat",
    padx=10,
    pady=6
)
bouton_suivant.pack(side=LEFT, padx=4)


bouton_dernier = Button(
    frame_bouton,
    text="Dernier >>",
    command=dernier,
    bg="#112542",
    fg="black",
    relief="flat",
    padx=10,
    pady=6
)
bouton_dernier.pack(side=LEFT, padx=4)


fenetre.mainloop()