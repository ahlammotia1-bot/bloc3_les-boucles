nombre_secret = 37
essais = 0
while True:
    nombre = int(input("Nombre: "))
    essais = essais+1
    if nombre == nombre_secret :
        print(f"bravo trouvee en {essais} essais ")  
        break   
    elif nombre>nombre_secret:
        print("trop grand")   
    else:
         print("trop petit")

