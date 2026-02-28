
nbr1 = float(input("Entrez le premier nombre : "))
nbr2 = float(input("Entrez le deuxième nombre : "))


print("\nLe menu:")
print("1 : addition")
print("2 : soustraction")
print("3 : multiplication")
print("4 : division")


choix = input("Votre choix : ")

if choix == "1":
    resultat = nbr1 + nbr2
    print("Résultat :", nbr1, "+", nbr2, "=", resultat)

elif choix == "2":
    resultat = nbr1 - nbr2
    print("Résultat :", nbr1, "-", nbr2, "=", resultat)

elif choix == "3":
    resultat = nbr1 * nbr2
    print("Résultat :", nbr1, "*", nbr2, "=", resultat)

elif choix == "4":
    if nbr2 == 0:
        print("Erreur")
    else:
        resultat = nbr1 / nbr2
        print("Résultat :", nbr1, "/", nbr2, "=", resultat)

else:
    print("Choix invalide.")