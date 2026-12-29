duree = int(input("Durée en secondes : "))

heures = duree // 3600
minutes = (duree % 3600) // 60
secondes = duree % 60

print(f"{heures} h {minutes:02d} min {secondes:02d} s")