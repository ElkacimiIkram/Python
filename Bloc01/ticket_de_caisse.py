
produit=input("Produit:")

prix=float(input("Prix:"))

quantité=int(input("Quantité:"))

remise_prd= int(input("Remise %: "))

total = prix * quantité
remise = total * remise_prd / 100
a_payer = total - remise
print(f"À payer : {a_payer:.2f} DH")
 


