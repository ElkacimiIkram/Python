nbr1=int(input("nbr1:"))
nbr2=int(input("nbr2:"))

if (nbr1==0 or nbr2==0):
    print("Null")

elif (nbr1 > 0 and nbr2 > 0 ) or (nbr1 < 0 and nbr2 < 0):
    print("positif")
else :
    print("negatif")
 