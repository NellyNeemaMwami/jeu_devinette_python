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
# cette fonction permet de jouer au jeu de devinette
def jeu_devinette():
    tentatives = 0
    a = demander_nombre()
    tentatives +=1
    nombre_magique = random.randint(1, 100)
    
    while (a != nombre_magique) : 
    
        if (a > nombre_magique ) :
            print (' Votre nombre est supérieur au nombre attendu , essayez encore ')
        elif (a < nombre_magique ) :
            print (' Votre nombre est inférieur au nombre attendu , essayez encore')
        
        if tentatives == 20:
            print ('Vous avez dépassé le nombre de tentatives autorisées')
            print ('Le nombre magique était : ', nombre_magique)
            break
        a = demander_nombre()
        tentatives +=1
    if (a == nombre_magique) :
        print (' Félicitations , vous avez trouvé le nombre magique en ', tentatives, 'tentatives')
        print ('Le maximum de tentatives autorisées était de 20')
        print ('Au plaisir de vous revoir pour une nouvelle partie')

    return tentatives

résultat = jeu_devinette()