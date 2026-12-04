# 4. Clasificador de Números
# Pide un número al usuario e indica si es: Positivo-Par, Positivo-Impar, Negativo-Par, Negativo-Impar o Cero.
# num = int(input('Ingrese el número que prefiera (puede ser positivo o negativo): '))

# if (num % 2) == 0 and num > 0:
#     print(f'El número elegido es {num} y es positivo y par')
# elif (num % 2) == 1 and num > 0:
#     print(f'El número elegido es {num} y es positivo e impar')
# elif (num % 2) == 0 and num < 0:
#     print(f'El número elegido es {num} y es negativo y par')
# elif (num % 2) == 1 and num < 0:
#     print(f'El número elegido es {num} y es negativo e impar')
# else:
#     print(f'El número elegido es {num} y es el 0')

# 3. Calculadora de Descuentos
# Solicita el precio de un producto y la cantidad comprada. Si el total supera los $100,
# aplica un 15% de descuento. Muestra el subtotal, el descuento aplicado y el total final.

# precioProducto = float(input('Ingrese el valor del producto que desea comprar (se puede poner precios con decimales)'))
# descuentoAplicado = precioProducto * 0.15
# precioFinalTotal = precioProducto - (precioProducto * 0.15)

# if precioProducto >= 100:
#     print(f'''Valor del producto: {precioProducto}
#     Descuento que se aplicara: 15%
#     Descuento aplicado: {descuentoAplicado}
#     Total de la compra: {precioFinalTotal}''')
# elif precioProducto < 100 and precioProducto > 0:
#     print(f'''Valor del producto: {precioProducto}
#     Descuento que se aplicara: ninguno
#     Total de la compra: {precioProducto}''')
# else: 
#     print('Porfavor ingresar un valor superior a cero para que el sistema pueda hacer el descuento correspondiente.')

# 2. Verificador de Edad y Acceso
# Pide al usuario su año de nacimiento. Calcula su edad y
# muestra si es mayor de edad (18+). Si tiene menos de 18,
# indica cuántos años le faltan para la mayoría de edad.

anioNacimiento = int(input('Ingrese su año de nacimiento:'))
edadDeLaPersona = 2026 - anioNacimiento
if edadDeLaPersona >= 18 and edadDeLaPersona <= 122:
    print(f'Usted tiene {edadDeLaPersona}. Tiene acceso')
elif edadDeLaPersona < 18 and edadDeLaPersona > 0:
    print(f'Usted tiene {edadDeLaPersona}. Le feltan {18 - edadDeLaPersona} para los 18, Lo sentimos no ah conseguido el acceso.')
else:
    print('Porfavor poner una edad realista y que sea mayor a 0 o que no supere los 122.')