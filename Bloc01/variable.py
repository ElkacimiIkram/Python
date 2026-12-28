 #================VARIABLES==========================================
prenom = "Lina"
age = 22
print(prenom, age)
age = 23 
print(prenom, age)
#=====================================================================
age = int(input("ton age:")) #INPUT DONNE LA POSSIBLITY D'ECRIRE 
print (age+1)
#=====================================================================
import math    
print(17 / 5, 17 // 5, 17 % 5)
print(3 ** 2, math.sqrt(9))
#====================================================================
prix = 12.5
print(f"Prix : {prix:.2f} DH")
#====================================================================
print (type(12)) #int
print (type("12")) #str
print(type (12.6)) #float
 

saisie = input(("Entre un nombre : "))
print("Sans int() :", saisie * 2)          #  "5" -> "55"
print("Avec int() :", int(saisie) * 2)     #  "5" -> 10 

# ou utilise cette methode pour changer le nbr str -> int  :
saisir= int(input("enter un nbr"))
print(saisir**3) #27
#======================================================================
# 3. Échange de valeurs
a = 1
b = 2
a, b = b, a
print("a = {a}, b = {b}")  



