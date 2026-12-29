# age = 18
# if age >= 18:
#     print("majeur")
# else:
#     print("mineur")

# #===================

# print(5 == 5, 5 != 3)
# print(18 >= 18, 18 > 18)

# #===================

# note = 13
# if note >= 14:
#     print("bien")
# elif note >= 10:
#     print("passable")
# else:
#     print("non admis")

# #====================
# note = 13
# print(note >= 0 and note <= 20)
# print(note < 0 or note > 20)

# #====================

# print(17 >= 18)
# print(18 >= 18)
# print(19 >= 18)

# #====================


#++++++++++++
#Exercice
#++++++++++++
#1
nombre = int(input("Entrer un nombre entier :"))
if nombre % 2 == 0:
    print("ce nombre est pair")
else:
    print("ce nombre est impair")
#2
note = 16
if note >= 10:
    print("bien")
elif note >=14:
    print("passable")
else:
    print("non admis")

#3-Écris la condition « la note est entre 0 et 20 », puis la condition contraire.
if note >0 and note <= 20:
    print("note entre 0 et 20")
if note < 0 or note > 20:
    print("conraire condition")