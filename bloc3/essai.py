for n in range(1, 4):
    print("tour", n)

total = 0
for n in range(1, 4):
    total = total + n
    print("tour", n, "total", total)

n = 1
while n <= 3:
    n = n + 1 
print("n à la sortie :", n)


for n in range(1, 8):
    if n == 3:
        continue
    if n == 6:
        break
    print(n)


#===========
#Exercice:
#===========

total = 0
for i in range(4):
    print("n :",i)

n = 1
while n <= 3:
    print("n à la sortie :", n)

for i in range(1,10):
    if i == 4:
        continue
    elif i == 8:
        break
    else:
        print("i :",i)

while True:
    word = input("Entrez un mot <stop> pour stop:")
    if word == "stop":
        break
# Entrez un mot <stop> pour stop:hjf
# Entrez un mot <stop> pour stop:dj
# Entrez un mot <stop> pour stop:stop
# le programme stop 