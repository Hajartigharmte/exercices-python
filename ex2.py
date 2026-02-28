
contacts = []

continuer = True

while continuer:
    print("\nMENU :")
    print("1. Ajouter un contact")
    print("2. Afficher les contacts")
    print("3. Quitter le programme")
    
    choix = input("\nChoisir une option (1, 2 ou 3) : ")
    
    if choix == "1":
        nouveau_contact = input("Entrez le nom du contact : ")
        contacts.append(nouveau_contact)
        print(f"'{nouveau_contact}' a été ajouté avec succès.")

    elif choix == "2":
        print("\nListe des contacts :")
        if not contacts:
            print("Le carnet est vide.")
        else:
            for index, nom in enumerate(contacts, start=1):
                print(f"{index}. {nom}")

    elif choix == "3":
        print("Au revoir ")
        continuer = False  

    else:
        print("Option invalide.")