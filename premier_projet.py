print("Bonjour")
print("Bienvennue sur acad word ")
print()
def creation_de_nom_utilusateur():
    nom = ""
    while nom == "":
        nom = input("Comment voulez-vous vous appeler ? ")
        print()
        if nom == "":
            print("Veuillez saisir un nom d'utilisateur !!! ")
            print()
    return nom  

def determination_de_âge():
    âge = 0
    while âge == 0:
        âge_str = input("Veuillez saisir votre âge : ")
        try:
            âge = int(âge_str)
        except ValueError:  
            print("Veuillez saisir des chiffres pour l'âge !!! ")
            print()
    return âge

def creation_de_mot_passe(nom_utilisateur):  
    mot_de_passe = ""
    while mot_de_passe == "":
        mot_de_passe = input("Veuillez créer un mot de passe pour la sécurité de votre compte : ")
        if mot_de_passe == "":
            print("La création d'un mot de passe est obligatoire !!! ")
    print()
    confirmation = input("Veuillez confirmer votre mot de passe : ")
    

    while mot_de_passe != confirmation:
        print("Les mots de passe ne correspondent pas.")
        print()
        confirmation = input("Veuillez confirmer à nouveau : ")
        print()
        
    print("Bienvenue, " + nom_utilisateur)

#Questionnaire

print("Maintennt passons au question  ")
def question(question ,r1 ,r2 ,r3, r4 ,bonne_reponse):
    global points
    print()
    print(question)
    print()
    print(r1)
    print(r2)
    print(r3)
    print(r4)
    print()
    reponse=input("votre réponse : ")
    a=("a")
    b=("b")
    c=("c")
    d=("d")
    print()
    while reponse=="":
        print("veuillez donner une réponse!!! ")
        reponse=input("votre réponse : ")
    if  reponse.lower() !=bonne_reponse :
        
        print("faux ,la bonne réponse est "+bonne_reponse  )
    else :
        print("Vrai , c'est la bonne réponse, Bravo  " )
        points += 4
points=0
nom_utilisateur = creation_de_nom_utilusateur()
age_utilisateur = determination_de_âge()
creation_de_mot_passe(nom_utilisateur)
question("Quelle est la capitale de la France ?","a = MARSEILLE",  "b = NICE", "c = Paris", "d = NANTES","c")
question("Quelle est la capitale de l'ITALIE ?","a = ROME",  "b = VENISE", "c = PariS", "d = NANTES","a")
question("Quelle est la capitale du MALI ?","a = ABIDJAN",  "b = BAMAKO", "c = DAKAR", "d = BADALABOUGOU","b")
question("Quelle est la capitale du SENEGAL?","a = MARSEILLE",  "b = NIAME", "c = BOBODJOULASSO", "d = dakar","d")
question("Quelle est la capitale de la suisse ?","a = Berne.",  "b = Buenos Aires", "c = Paris", "d = Accra ","a")
print()
print("vous avez un score de " +str(points) +" points")
print()
if points<=8:
    print("Ne vous décourager pas !!!")
if points==12:
    print("Passable ; vous pouvez faire mieux ")
if points==16:
    print("Génial, vous êtes innaretable ")
if points>=18:
    print("Excellent, vous avez un cerveaux en or")