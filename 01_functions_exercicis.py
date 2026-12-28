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

print ("\n EXERCICI 7: ")

def factorial (num):
    res = 1
    comptador = 1
    while comptador <= num:
        res *= comptador
        comptador += 1
    return res

def num_maxim (numeros):
    valor_maxim = numeros[0]
    for numero in numeros:
        if numero > valor_maxim:
            valor_maxim = numero
    return valor_maxim

print(factorial (3))
print(f"El màxim és {num_maxim([15, 3, 43, 10, 20])}")

# Exercici 8: Comptar vocals
# Crea una funció comptar_vocals(text) que rebi una cadena de text i retorni quantes vocals
# (a, e, i, o, u) conté. Ha de funcionar tant amb majúscules com amb minúscules.

print ("\n EXERCICI 8:")
def comptar_vocals (text):
    vocals = "aeiouàèéíòóúïü"
    comptador = 0
    for lletra in text.lower():
        if lletra in vocals:
            comptador += 1
    return comptador

print (f"Hi han {comptar_vocals('Hi han x vocals en aquesta frase')} vocals en aquesta frase")

# Exercici 9: Retorn múltiple (mínim i màxim)
# Crea una funció minim_i_maxim(numeros) que rebi una llista de números i retorni tant el valor
# mínim com el valor màxim alhora. Desempaqueta el resultat en dues variables.

print ("\n EXERCICI 9: ")

def minim_i_maxim (numeros):
    min = numeros[0]
    max = numeros[0]

    for num in numeros:
        if num < min:
            min = num
        elif num > max:
            max = num
    return max, min

print (minim_i_maxim([1,2,3,12,1,0]))

# Exercici 10: Palíndrom
# Crea una funció es_palindrom(text) que retorni True si una paraula es llegeix igual d'esquerra a dreta
# que de dreta a esquerra (ignorant majúscules i minúscules), i False en cas contrari.
print ("\n EXERCICI 10: ")

def es_palindrom (text):
   text_net = text.lower()
   return text_net == text_net[::-1]

print (es_palindrom("Anna"))
print (es_palindrom("cara"))
            