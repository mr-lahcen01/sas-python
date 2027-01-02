def est_premier(n):
    if n < 2:
        return False

    for i in range(2, n):
        if n % i == 0:
            return False

    return True


def compter_premiers(limite):
    compteur = 0

    for n in range(2, limite + 1):
        if est_premier(n):
            compteur += 1

    return compteur

print(est_premier(97))       
print(est_premier(91))     
print(compter_premiers(100))  