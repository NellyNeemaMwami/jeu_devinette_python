import random
# cette fonction permet de demander à l'utilisateur un nombre entre 1 et 100 et de vérifier que l'entrée est valide
def demander_nombre():
    while True:
        try:
            a = int(input('entrez un nombre entre 1 et 100: '))
            if a < 1 or a > 100:
                print('le nombre doit être compris entre 1 et 100')
                continue
            return a
        except ValueError:
            print('invalide')
# cette fonction permet de demander à l'utilisateur de choisir un niveau de difficulté 
# et de retourner le nombre de tentatives correspondant à ce niveau de difficulté
def choix_de_difficulte():
    while True:
        print('Choisissez votre niveau de difficulté :')
        print(' 1. Facile')
        print(' 2. moyen')
        print(' 3. difficile')
        choix = input('Choisissez un niveau de difficulté: ')
        if choix not in ['1','2','3']:
            # ou if choix != '1' and choix != '2' and choix != '3':
            print('Le choix doit être 1,2 ou 3')
            continue
        if choix == '1':
            return 20, 100
        elif choix == '2' :
            return 10, 200
        elif choix == '3' :
            return 5, 300
        # Le premier return est pour le nombre des tentatives et le second est pour le score
               
# cette fonction permet de jouer au jeu de devinette
def jeu_devinette():
    max_tentatives , score = choix_de_difficulte()
    tentatives = 0
    nombre_magique = random.randint(1, 100)
    a = demander_nombre()
    tentatives +=1
    
    while (a != nombre_magique) : 
        if (a > nombre_magique ) :
            print (' Votre nombre est supérieur au nombre attendu , essayez encore ')
        elif (a < nombre_magique ) :
            print (' Votre nombre est inférieur au nombre attendu , essayez encore')
        if score >= 10 :
            score -= 10
            print ('votre score devient alors :', score)
        else :
            score = 0
            print('votre score actuel est:', score)
        if tentatives == max_tentatives:
            print ('Vous avez  atteint le nombre maximal de tentatives autorisées')
            print ('Le nombre magique était : ', nombre_magique)
            print ('Au plaisir de vous revoir pour une nouvelle aventure')
            score = 0
            break
        a = demander_nombre()
        tentatives +=1
    if (a == nombre_magique) :
        print (' Félicitations , vous avez trouvé le nombre magique en {} tentatives et votre score est de {} points.'.format(tentatives, score ))
        print ('Le maximum de tentatives autorisées était de ', max_tentatives)
        print ('Au plaisir de vous revoir pour une nouvelle partie')
    print ('Votre score final est :', score )
    return score

# cette fonction va permettre à l'utilisateur de recommancer le jeu 
def jouer_jeu () :
    while True :
        jeu_devinette()
        while True :
            choice = input('Souhaitez-vous recommencer une partie? (Oui/non):').lower()
            if choice == 'oui':
                break 
            elif choice == 'non':
                print ("Merci d'avoir joué. À bientôt !")
                return 
            else :
                print('Réponse non valide. Veuillez répondre par oui ou non')
jouer_jeu()