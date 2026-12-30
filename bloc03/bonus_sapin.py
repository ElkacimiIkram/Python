 

hauteur=int(input("hauteur"))
n=1
espace = hauteur-1
for i in range (hauteur):
    print (" " * espace , "*"*n)
    n=n+2
    espace = espace - 1

