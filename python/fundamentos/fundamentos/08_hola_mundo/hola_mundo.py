# hola_mundo.py (Versión SIN respuestas)


# 1. Imprime "Hola, mundo"
#    Reemplaza el comentario con el código necesario para que, al ejecutar,
#    aparezca en pantalla la frase "Hola, mundo".
#    Ejemplo de uso: print("Mensaje")
# ---------------------------------------------------------------
# print('Hola, mundo')




# 2. Imprime "Hola, Valeria" con el nombre en una variable
#    a) Concatenación usando comas
#    b) Concatenación usando +
# ---------------------------------------------------------------
# nombre = "Valeria"
# saludo = "Hola,"


# a) Usando comas
# print(saludo, nombre)


# b) Usando +
# print(saludo + " " + nombre)




# 3. Imprime "Hola 156!" con el número en una variable
#    a) Usando comas
#    b) Usando + (esto podría dar error si no conviertes el número a str)
# ---------------------------------------------------------------
numero = 156


# a) Usando comas
# print('Hola', numero, "!")


# b) Usando +
# print('hola' + " " + numero + "!")
# print('hola' + " " + str(numero) + "!")



# 4. Imprime "Me encanta comer X e Y" con dos de tus comidas favoritas
#    a) Usando .format()
#    b) Usando f-strings
# ---------------------------------------------------------------
comida1 = "pizza"
comida2 = "hamburguesas"


# a) Con .format()
# print('Me encanta comer {} y {}'.format(comida1, comida2))


# b) Con f-string
# print(f'Me encanta comer {comida1} y {comida2}')




# Desafío bonus: Usa al menos un método de cadena adicional.
# Ejemplo: .upper(), .lower(), .replace(), etc.
# ---------------------------------------------------------------
# print(f'Me encanta comer {comida2.upper()} con {nombre.lower()}')

# Desafío extra: 
# Crear una lista con las letras separadas de la palabra 
# "Parangaricutirimicuaro". 
# Crear 4 variables con palabras ultilizando las letras 
# de esta lista. (Utilizando posiciones). 
# Uniendolas en una frase final

listaPalabra = ["P", "a", "r", "a", "n", "g", "a", "r", "i", "c", "u", "t", "i", "r", "i", "m", "i", "c", "u", "a", "r", "o"]

acuario = listaPalabra[1] + listaPalabra[9] + listaPalabra[10] + listaPalabra[3] + listaPalabra[7] + listaPalabra[8] + listaPalabra[21]
print(acuario)
agua = listaPalabra[1] + listaPalabra[5] + listaPalabra[10] + listaPalabra[3]
print(agua)
panama = listaPalabra[0] + listaPalabra[1] + listaPalabra[4] + listaPalabra[3] + listaPalabra[15] + listaPalabra[6]
print(panama)
gato = listaPalabra[5] + listaPalabra[1] + listaPalabra[11] + listaPalabra[21]
print(gato)