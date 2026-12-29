# 3 x Cahier
# Total   : 37.50 DH
# Remise  : 3.75 DH
# À payer : 33.75 DH
Article = input("Article_Name:")
Prix = float(input("Prix:"))
Quantité = int(input("Quantité:"))
Remise_en_per = float(input("Remise % :"))

Total = Prix * Quantité
Remise_enDH = (Remise_en_per * Total ) / 100 
A_Payer = Total - Remise_enDH
#==================================
print(f"{Quantité } x {Article}")
print(f"Total : {Total:.2f} DH")
print(f"Remise : {Remise_enDH:.2f} DH")
print(f"À payer : {A_Payer:.2f} DH")