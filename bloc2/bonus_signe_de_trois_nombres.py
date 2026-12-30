a = float(input("Premier nombre : "))
b = float(input("Deuxième nombre : "))
c = float(input("Troisième nombre : "))

if a == 0 or b == 0 or c == 0:
    print("nul")
elif (a > 0 and b > 0 and c > 0) or (a < 0 and b < 0 and c < 0):
    print("positif")
else:
    print("négatif")
