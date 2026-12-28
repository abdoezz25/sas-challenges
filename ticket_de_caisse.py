article =input("entrer l'article : ")
prix =int(input(f"entrer le prix de {article} : "))
Quantite=int(input("entrer la quantite"))
remise=int(input(f"entrer le pourcentage remise  de {article} : "))
total=prix*Quantite
re=(total*remise)/100
total_final=total-re
print(round(total_final,2))



