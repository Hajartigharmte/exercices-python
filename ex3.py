
mot_de_passe_correct = "python123"

motPass = input("Veuillez saisir le mot de passe : ")


while motPass != mot_de_passe_correct:
    print("Mot de passe incorrect.")
    motPass = input("Veuillez saisir le mot de passe : ")


print("Mot de passe correct !")