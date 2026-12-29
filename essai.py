# prenom = "lahcen"
# age = 22
# print("my name is {} and my age is {}".format(prenom,age))
# prenom = "Lahcen"
# age = 23
# print("my name is {} and my age is {}".format(prenom,age))

# #=================

# print("7" + "3") 
# print(int("7") + int("3"))  
# print(float("12.5") + 1)     #==> 13.5

# #=================

# age = int(input("Ton âge : "))
# print(age + 1)

# #=================

# import math 
# a = 17
# b = 5
# c = 16
# print("division reelle:", a / b)
# print("division entiere :", a // b)
# print("reste de division :", a % b)
# print("puissance 2 de b est: ", b ** 2)
# print("racine carre de c est :", math.sqrt(c))

# #=================

# prix = 12.5
# print(f"Prix : {prix:.2f} DH")
# #=================

#++++++++++++
#Exercice
#++++++++++++
#(1)
print("type of 12 est:",type(12))    #<class 'int'>
print("type of '12' est:",type('12'))#<class 'str'>
print("type of 12.5 est:",type(12.5))#<class 'float'>
#(2)
nb = input("entre un nombre :")             # 123
print("le double de ce nombre est : ",nb*2) #==>123123
nb = int(input("entre un nombre :"))
print("le double de ce nombre est : ",nb*2)
#(3)
a = 1
b = 2
#methode:1
c = a
a = b
b = c
print("a = ",a,"b = ",b)
#methode:2 
a = "abc"
b = "jsd"
a = a + b
b = a - b
b = a - b
print("a = ",a,"b = ",b)