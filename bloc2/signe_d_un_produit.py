nb1 = int(input("Premier nombre :"))
nb2 = int(input("Deuxième nombre :"))
if nb1 == 0 or nb2 == 0:
    print("Produit Nul")
elif (nb1 < 0 and nb2 > 0) or (nb1 > 0  and nb2 < 0):
    print("Produit négatif")
else:
    print("Produit positif")