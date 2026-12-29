# Prix = float(input("Prix au compteur :"))
# hr = int(input("Heure (0 à 23) :"))
# if hr >= 0:
#     if 




Prix = float(input("Prix au compteur :"))
hr = int(input("Heure (0 à 23) :"))
a_payer = 0
Erreur = Prix < 0 or hr > 23 or hr < 0
if Erreur:
    print("erreur")
elif (hr >= 6 and hr < 20):
    a_payer = Prix
    print(f"À payer :{a_payer:.2f} DH")
else:
    a_payer = Prix * 1.5
    print(f"À payer :{a_payer:.2f} DH")