# Profe perdonenos lo queremos mucho 🙏 nos pasamos un poquito 🤏
nombre = input("Ingrese el nombre: ")
nota1 = float(input("Ingrese la nota 1: "))
nota2 = float(input("Ingrese la nota 2: "))
nota3 = float(input("Ingrese la nota 3: "))

notas = [nota1, nota2, nota3]

if min(notas) >= 1.0 and max(notas) <= 7.0:
    promedio = sum(notas) / len(notas)
    mayor = max(notas)
    menor = min(notas)

    if promedio >= 6.0:
        clasificacion = "Sobresaliente"
    elif promedio >= 4.0:
        clasificacion = "Aprobado"
    else:
        clasificacion = "Reprobado"

    print(f"Nombre: {nombre}")
    print(f"Promedio: {promedio:.2f}")
    print(f"Mayor: {mayor}")
    print(f"Menor: {menor}")
    print(f"Clasificación: {clasificacion}")
else:
    print("Los datos no son válidos.")

catalogo = {"cuaderno": 2000, "lapiz": 1000, "mochila": 15000}

cliente = input("Nombre del cliente: ").strip().title()
producto = input("Producto: ").strip().lower()
cantidad = int(input("Cantidad: "))
pregunta = input("Quiere ingresar otro producto?: ").upper() #(Y/N)

if pregunta == "Y":
    producto2 = input("Producto: ").strip().lower()
    cantidad2 = int(input("Cantidad: "))

    if producto2 not in catalogo:
        print("Error: El producto no existe en el catálogo.")
    elif cantidad2 <= 0:
        print("Error: La cantidad debe ser un entero positivo.")
    else:
        subtotal = catalogo[producto2] * cantidad2 + catalogo[producto] * cantidad
    
    if subtotal >= 30000:
        porcentaje = 0.15
    elif subtotal >= 15000:
        porcentaje = 0.10
    else:
        porcentaje = 0.0
    
    descuento = int(subtotal * porcentaje)
    total = subtotal - descuento

    print(f"Cliente: {cliente}")
    print(f"Productos: {producto} y {producto2}")
    print(f"Cantidad los productos: producto1: {cantidad}. Producto2: {cantidad2}")
    print(f"Subtotal: ${subtotal:,}".replace(",", "."))
    print(f"Descuento: ${descuento:,}".replace(",", "."))
    print(f"Total: ${total:,}".replace(",", "."))

elif pregunta == "N":
    if producto not in catalogo:
        print("Error: El producto no existe en el catálogo.")
    elif cantidad <= 0:
        print("Error: La cantidad debe ser un entero positivo.")
    else:
       subtotal = catalogo[producto] * cantidad

    if subtotal >= 30000:
        porcentaje = 0.15
    elif subtotal >= 15000:
        porcentaje = 0.10
    else:
        porcentaje = 0.0

    descuento = int(subtotal * porcentaje)
    total = subtotal - descuento

    print(f"Cliente: {cliente}")
    print(f"Producto: {producto}")
    print(f"Cantidad: {cantidad}")
    print(f"Subtotal: ${subtotal:,}".replace(",", "."))
    print(f"Descuento: ${descuento:,}".replace(",", "."))
    print(f"Total: ${total:,}".replace(",", "."))
else:
    print('Porfavor ingresar Y o N para poder responder la pregunta.')

categorias_permitidas = ("estudiante", "expositor")

registro = {
    "nombre": input("Nombre ficticio: ").strip(),
    "edad": int(input("Edad: ")),
    "categoria": input("Categoría(estudiante/expositor): ").strip().lower(),
    "inscripcion": input("Inscripción (si/no): ").strip().lower(),
    "codigo": input("Código(siempre al inicio con LV): ").strip()
}

codigo = registro["codigo"]
codigo_valido = len(codigo) == 6 and codigo.isalnum() and codigo[:2] == "LV"

if registro["edad"] < 15 or registro["edad"] > 99:
    print("Acceso denegado: la edad debe estar entre 15 y 99 años.")
    if registro["categoria"] not in categorias_permitidas:
        print("Acceso denegado: categoría no permitida.")
        if registro["inscripcion"] != "si":
            print("Acceso denegado: requiere inscripción activa ('si').")
            if not codigo_valido:
                print("Acceso denegado: código inválido.")
            else:
                print('No existe otro problema')
        elif not codigo_valido:
            print("Acceso denegado: código inválido.")
        else:
            print('No existe otro problema')
    elif registro["inscripcion"] != "si":
        print("Acceso denegado: requiere inscripción activa ('si').")
        if not codigo_valido:
            print("Acceso denegado: código inválido.")
        else:
            print('No existe otro problema')
    elif not codigo_valido:
        print("Acceso denegado: código inválido.")
    else:
        print('No existe otro problema')
elif registro["categoria"] not in categorias_permitidas:
    print("Acceso denegado: categoría no permitida.")
    if registro["inscripcion"] != "si":
        print("Acceso denegado: requiere inscripción activa ('si').")
        if not codigo_valido:
            print("Acceso denegado: código inválido.")
        else:
            print('No existe otro problema')
    elif not codigo_valido:
        print("Acceso denegado: código inválido.")
    else:
        print('No existe otro problema')
elif registro["inscripcion"] != "si":
    print("Acceso denegado: requiere inscripción activa ('si').")
    if not codigo_valido:
        print("Acceso denegado: código inválido.")
    else:
        print('No existe otro problema')
elif not codigo_valido:
    print("Acceso denegado: código inválido.")
else:
    print(f"Acceso autorizado: {registro['nombre']}.")