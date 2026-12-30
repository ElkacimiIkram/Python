prix=float(input("PRIX:"))
heure=int(input("l'heure"))

if (heure <0 or heure >23):
    print("invalide")
elif (heure>=20 or heure<=6) :
    prix_payer= prix * 1.5
else:
    prix_payer=prix

print(f"{prix_payer}")
