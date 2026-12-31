h = int(input("Hauteur :"))
for i in range(1,h+1):
    print(" " * (h-i+1),"*" *(2*i-1))
    
# for i in range(h):
#     print(" " * (h-i),"*" *(2*i+1))
    
# for i in range(h):
#     espaces = " "*(h-i)
#     etoiles = "*"*(2*i+1)
#     print(espaces+etoiles)