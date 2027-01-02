def double(x):
    return x * 2
print(double(4))
print(double(10) + 1)

#===================

def double_affiche(x):
    print(x * 2)

def double(x):
    return x * 2
a = double_affiche(4)
b = double(4)
print("a =", a)
print("b =", b, "et b + 1 =", b + 1)



def prix_et_remise(prix):
    return prix, prix * 0.2
prix, remise = prix_et_remise(100)
print(prix, remise)

# #====================

def double(x):
    return x * 2

assert double(0) == 0
assert double(4) == 8
assert double(-1) == -2
print("tout va bien")


#exercise
# Dans le deuxième exemple, pourquoi a vaut None ? Explique-le avec tes mots.
# Change un assert pour qu’il soit faux, lance le programme et lis le message en partant de la dernière ligne.
# Transforme ton challenge « Mention d’une note » en fonction mention(note) qui renvoie un texte.
#(1)
def double_affiche(x):
    print(x * 2)

def double(x):
    return x * 2
a = double_affiche(4)
b = double(4)
print("a =", a) 
# a vaut  None car double_affiche(4)  print seulement 4*2 , 
# ne la return pas. en python une fonction qui n'a pas
# de return est retourne par defaut None   

#(2)
def double(x):
    return x * 2
assert double(0) == 1

# assert double(0) == 1
#           ^^^^^^^^^^^^^^
#AssertionError

#(3)
note = int(input("Entrez la note : "))
def mention(note):
    if note < 0 or note > 20:
        print("Note invalide")
    elif note >= 16:
        print("Très bien")
    elif note >= 14:
        print("Bien")
    elif note >= 12:
        print("Assez bien")
    elif note >= 10:
        print("Passable")
    else:
        print("Non admis")