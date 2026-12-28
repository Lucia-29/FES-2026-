###
# EXERCICIS (funcions)
###

# Exercici 1: Funció de salutació
# Crea una funció saludar_a(nom, salutacio="Hola") que imprimeixi la salutació seguida del nom.
# Prova-la amb i sense el segon argument.

print ("EXERCICI 1: ")

def saludar_a (nom):
    print (f"Hola {nom}!")
def saludar_a2 (nom, salutacio = "Hola "):
    print (salutacio +  nom)

saludar_a("Marc")
saludar_a2 ("Clara")

# Exercici 2: Parell o senar
# Crea una funció es_parell(numero) que retorni True si el número és parell i False si no ho és.

print ("\n EXERCICI 2: ")

def es_parell (numero):
    comprobacio = False
    if numero %2 == 0:
        comprobacio = True
    return comprobacio

print (es_parell(4))
print (es_parell(13))

        
# Exercici 3: Mitjana d'una llista
# Crea una funció mitjana(numeros) que rebi una llista de números i en retorni la mitjana.
# Fes servir un bucle for.

print ("\n EXERCICI 3: ")

def mitjana_llista (numeros):
    suma = 0
    for num in numeros:
        suma += num

    return suma / len(numeros)
    

print (mitjana_llista([1,2,3,4,5,6,7]))

# Exercici 4: Suma amb *args
# Crea una funció sumar_tot(*args) que retorni la suma de tots els números rebuts.
# Prova-la amb 2, 5 i 10 arguments.

print ("\n EXERCICI 4:")

def sumar_tot(*args):
    suma = 0
    for num in args:
        suma += num
    return suma

print (sumar_tot(1,4,7,9))

# Exercici 5: Taula de multiplicar
# Crea una funció taula_multiplicar(numero, limit=10) que imprimeixi la taula de multiplicar
# del número fins al límit indicat, fent servir range().

print("\n EXERCICI 5:")

def taula_multiplicacio (num, limit=10):
    for num1 in range(0,limit+1):
        print(f"{num} * {num1} = {num*num1}")

taula_multiplicacio (6)
taula_multiplicacio (8, 11)
# Exercici 6: Informació amb **kwargs
# Crea una funció mostrar_perfil(**kwargs) que imprimeixi cada parella clau: valor.
# Crida-la amb les dades d'un estudiant (nom, edat, grau).

print ("\n EXERCICI 6: ")
def mostrar_perfil(**kwargs):
    for clau, valor in kwargs.items():
        print(f"{clau}:{valor}")

mostrar_perfil(nom = "Lucia", edat = 20, grau ="2n")

# Exercici 7: Reconvertir exercicis anteriors
# Torna a l'exercici del factorial (while) i del màxim d'una llista (for)
# i converteix-los en funcions que retornin el resultat.

# Exercici 8: Comptar vocals
# Crea una funció comptar_vocals(text) que rebi una cadena de text i retorni quantes vocals
# (a, e, i, o, u) conté. Ha de funcionar tant amb majúscules com amb minúscules.

# Exercici 9: Retorn múltiple (mínim i màxim)
# Crea una funció minim_i_maxim(numeros) que rebi una llista de números i retorni tant el valor
# mínim com el valor màxim alhora. Desempaqueta el resultat en dues variables.

# Exercici 10: Palíndrom
# Crea una funció es_palindrom(text) que retorni True si una paraula es llegeix igual d'esquerra a dreta
# que de dreta a esquerra (ignorant majúscules i minúscules), i False en cas contrari.

