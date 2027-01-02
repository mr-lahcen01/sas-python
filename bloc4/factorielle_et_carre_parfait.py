#methode 2
def factorielle(m):
    fact = 1
    while m > 0:
        fact = fact * m
        m = m - 1
    return fact
factorial = factorielle(3)
print(f"3! : {factorial}")

#==(methode recursive)
def factorielle(n):
    if n == 0:
        return 1
    else:
        return n*factorielle(n-1)   
    
a = factorielle(5)	
b = factorielle(0)
print(a,b)

#carre_parfait:    
def est_carre_parfait(nombre):
    if nombre < 0:
        return False
    if nombre == 0:
        return True
    for i in range(nombre//2):
        if i * i == nombre:
            parfait=True
            break
        else:
            parfait=False
    return parfait

print(est_carre_parfait(49))	
print(est_carre_parfait(50))
print(est_carre_parfait(0))
 
 
 

