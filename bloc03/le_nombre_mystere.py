


essai=0
secret=37

while True :
    n= int(input("donne n"))
    essai = essai + 1
    if n > secret :
       
        print(" donne plus petit ")
        
    elif n < secret :
        print("donne plus grand ")
    else :
        print("bravo , le nbr essai =", essai)
        break
    




