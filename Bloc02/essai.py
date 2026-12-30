#++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++
nbr = float(-4)  #int(input("donne un nbr:"))
if nbr%2 == 0 :
    print("pair")
else :
    print("impair")

#+++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++
# Bloc 02 

for age in (17, 18, 19):
    if age < 0:
        statut = "invalide"
    elif age < 18:
        statut = "Mineur"
    else:
        statut = "Majeur"
    print(f"Âge {age} : {statut}")

#++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++
note = float(input("Note: "))

if not (0 <= note <= 20):
    print("invalide")
elif note >= 16:
    print("Très bien")
elif note >= 14:
    print("Bien")
elif note >= 10:
    print("Admis")
else:
    print("Non Admis")











#a = [1,2]
#b = a
#b.append(3)
#print(a)