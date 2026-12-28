###
# EXERCICIS (diccionaris)
###

# Exercici 1: Crear un diccionari
# Crea un diccionari anomenat estudiant amb les claus "nom", "edat" i "assignatures"
# (aquesta última, una llista amb tres assignatures). Imprimeix-lo.

print("\nEXERCICI 1 \n")

estudiant = { "nom" : "Lucía", "edat": 20, "assignatures" : ["Matemàtiques", "Tecnologia", "Català"]}


# Exercici 2: Accedir i modificar
# Imprimeix la segona assignatura de l'estudiant i canvia'n l'edat a un valor nou.
print("\nEXERCICI 2 \n")
print (estudiant ["assignatures"][1])
estudiant ["edat"] = 4

# Exercici 3: Afegir i eliminar
# Afegeix la clau "grau" a l'estudiant i elimina després la clau "edat" amb del.
print("\nEXERCICI 3")

b = {"grau" : "2n"}
estudiant.update(b)
del estudiant["edat"] 
print (estudiant)

# Exercici 4: Comprovar claus
# Comprova amb in si existeixen les claus "nom" i "email" i imprimeix el resultat.
print ("\n EXERCICI 4: \n")
print("nom" in estudiant)
print ("email" in estudiant)

# Exercici 5: Recórrer un diccionari
# Recorre el diccionari amb un bucle for i items() i imprimeix cada parella com "clau: valor".
print ("\n EXERCICI 5: \n")

for clau, valor in estudiant.items():
    print (f"{clau} : {valor}")

# Exercici 6: Comptar paraules
# Donada la llista de paraules:
# paraules = ["sol", "lluna", "sol", "estrella", "lluna", "sol"]
# Crea un diccionari que indiqui quantes vegades apareix cada paraula.

print ("\n EXERCICI 6: \n")

paraules = ["sol", "lluna", "sol", "estrella", "lluna", "sol"]
contador = {}
for paraula in paraules:
    if paraula in contador:
        contador [paraula] += 1
    else:
        contador[paraula] = 1
print (contador)
