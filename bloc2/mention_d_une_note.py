# 16 et plus	Très bien
# 14 et plus	Bien
# 12 et plus	Assez bien
# 10 et plus	Passable
# moins de 10	Non admis
# plus petite que 0 ou plus grande que 20	Note invalide
note = int(input("Entrez la note : "))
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