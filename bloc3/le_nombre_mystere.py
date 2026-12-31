i = 0
while True:
    nbr = int(input("Ton nombre :"))
    i+=1
    if nbr == 37:
        print(f"Bravo, trouvé en {i} essais")
        break
    elif nbr < 37:
        print("trop petit")
    else:
        print("trop grand")