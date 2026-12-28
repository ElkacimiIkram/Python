
duré=int(input("donne la dureé:"))

heure = duré//3600
reste = duré%3600

minutes=reste//60
seconde =reste%60

print(f"heure:{heure} , minutes{minutes} seconde{seconde}")



