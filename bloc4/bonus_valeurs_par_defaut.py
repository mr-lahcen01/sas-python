def calcul_total(prix, remise=0, frais=5):
    reduction = prix * remise / 100
    total = prix - reduction + frais
    return total


resultat1 = calcul_total(100)
print("Test 1:", resultat1)

resultat2 = calcul_total(100, 10)
print("Test 2:", resultat2)

resultat3 = calcul_total(200, frais=0)
print("Test 3:", resultat3)

resultat4 = calcul_total(150, 20, 8)
print("Test 4:", resultat4)

resultat5 = calcul_total(250, remise=15, frais=8)
print("Test 5:", resultat5)