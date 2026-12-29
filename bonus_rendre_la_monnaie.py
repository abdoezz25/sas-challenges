montant = int(input("Monnaie à rendre : "))

for valeur in [50, 20, 10, 5, 2, 1]:
    nombre = montant // valeur
    montant = montant % valeur

    if valeur >= 20:
        print(f"Billets de {valeur} : {nombre}")
    else:
        print(f"Pièces de {valeur} : {nombre}")