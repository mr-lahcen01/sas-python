# Durée en secondes : 3725
# 1 h 02 min 05 s
duree = int(input("Durée en secondes : "))
heures = duree // 3600
minutes = (duree % 3600) // 60
secondes = duree % 60
print(f"{heures} h {minutes} min {secondes} s")