productos = {
    'M001': ['Alimento Premium', 'comida', 'DogPlus', 10, True, False],
    'M002': ['Arena Aglomerante', 'higiene', 'CatClean', 8, False, False],
    'M003': ['Snack Dental', 'snack', 'BiteJoy', 1, True, True],
    'M004': ['Shampoo Suave', 'higiene', 'PetCare', 0.5, False, True],
    'M005': ['Correa Nylon', 'accesorio', 'WalkPro', 0.3, True, False],
    'M006': ['Cama Mediana', 'accesorio', 'CozyPet', 2, False, False],
}

stock = {
    'M001': [32990, 12],
    'M002': [9990, 0],
    'M003': [5490, 25],
    'M004': [7990, 5],
    'M005': [11990, 7],
    'M006': [24990, 3],
}

def validar_s_n(valor):
    if valor == "S":
        return True
    elif valor == "N":
        return False
    else:
        return None

def validar_vacio(valor):
    if valor == "" or valor == " ":
        return False
    else:
        return True

def buscar_codigo(codigo):
    for producto in productos.keys():
        if producto == codigo:
            return True
    return False

def validar_numero(numero):
    try:
        numero = float(numero)
        return numero
    except ValueError:
        print("El valor ingresado no es un numero, intente nuevamente.")
        return validar_numero(input("Ingrese un valor numerico: "))

def unidades_categorias(categoria):
    total = 0
    for producto, valor in productos.items():
        if valor[1] == categoria:
            total += stock[producto][1]
    print(f"productos de la categoria {categoria}: {total}")

def buscar_precio(p_min, p_max):
    print(f"Valores e el rango de {p_min} a {p_max}.")
    for producto, valor in stock.items():
        if p_min <= valor[0] <= p_max:
            print(f" - {productos[producto][0]}: ${valor[0]}")

def actualizar_precio(codigo, nuevo_precio):
    if buscar_codigo(codigo):
        stock[codigo][0] = nuevo_precio
        return True
    else:
        return False

def agregar_producto(codigo, nombre, categoria, marca, peso, importante, cachorro, precio, unidades):
    if buscar_codigo(codigo):
        print("El codigo ingresado ya existe, intente nuevamente.")
        return False
    productos[codigo] = [nombre, categoria, marca, peso, importante, cachorro]
    stock[codigo] = [precio, unidades]
    return True

def eliminar_producto(codigo):
    if buscar_codigo(codigo):
        del productos[codigo]
        del stock[codigo]
        return True
    else:
        return False



def leer_menu():
    print("""
        ========== MENÚ PRINCIPAL ==========
        1. Unidades por categoría
        2. Búsqueda de productos por rango de precio
        3. Actualizar precio de producto
        4. Agregar producto
        5. Eliminar producto
        6. Salir
        =====================================

        """)
    while True:
        try:
            op = int(input("Ingrese una opción: "))
            break
        except ValueError:
            print("Opcion invalida, debe seer un numero.")
    return op

while True:
    match leer_menu():
        case 1:
            while True:
                categoria = input("Ingrese la categoria del producto a buscar: ").lower()
                if categoria in [valor[1] for valor in productos.values()]:
                    break
                else:
                    print("Categoria no valida, intente nuevamente.")
            unidades_categorias(categoria)
        case 2:
            p_min = validar_numero(input("Inrese el precio minimo: "))
            p_max = validar_numero(input("Inrese el precio maximo: "))
            buscar_precio(p_min, p_max)
        case 3:
            codigo = input("Ingrese el codigo del producto a actualizar: ").upper()
            nuevo_precio = validar_numero(input("Ingrese el nuevo precio: "))
            if actualizar_precio(codigo, nuevo_precio):
                print(f"Precio actualizado  {productos[codigo][0]} actualizado a ${nuevo_precio}.")
            else:
                print("El codigo no existe")
        case 4:
            while True:
                codigo = input("Ingrese el codigo del producto: ").upper()
                if validar_vacio(codigo) == False:
                    print("El codigo del producto no puede estar vacio o contener numeros, intente nuevamente.")
                    continue
                if buscar_codigo(codigo):
                    print("El codigo ingresado ya existe, intente nuevamente.")
                    continue
                else:
                    break
            while True:
                nombre = input("Ingrese el nombre del producto: ").capitalize()
                if validar_vacio(nombre) == False:
                    print("El nombre del producto no puede estar vacio o contener numeros, intente nuevamente.")
                    continue
                else:
                    break
            while True:
                categoria = input("Ingrese la categoria del producto: ").lower()
                if validar_vacio(categoria) == False:
                    print("La categoria del producto no puede estar vacia o contener numeros, intente nuevamente.")
                    continue
                else:
                    break
            while True:
                marca = input("Ingrese la marca del producto: ").capitalize()
                if validar_vacio(marca) == False:
                    print("La marca del producto no puede estar vacia o contener numeros, intente nuevamente.")
                    continue
                else:
                    break
            peso = validar_numero(input("Ingrese el peso del producto (en kg): "))
            while True:
                importante = validar_s_n(input("¿El producto es importante? (S/N): ").upper())
                if importante == None:
                    print("Opcion invalida, debe ingresar S o N.")
                else:
                    break

            while True:
                cachorro = validar_s_n(input("¿Es para cachorro? (s/n):").upper())
                if cachorro == None:
                    print("Opcion invalida, debe ingresar S o N.")
                else:
                    break

            precio = validar_numero(input("Ingrese el precio del producto: "))
            unidades = validar_numero(input("Ingrese la cantidad de unidades del producto: "))
            if agregar_producto(codigo, nombre, categoria, marca, peso, importante, cachorro, precio, unidades):
                print(f"Producto {nombre} agregado.")
            else:
                print("Error al agregar el producto.")
            

        case 5:
            codigo = input("Ingrese el codigo del producto a eliminar: ").upper()
            if validar_vacio(codigo) == False:
                print("El codigo del producto no puede estar vacio o contener numeros, intente nuevamente.")
            elif eliminar_producto(codigo):
                print(f"Producto eliminado.")
            else:
                print(f"Producto no encontrado.")
        case 6:
            print("Saliendo de el menu... ")
            break
        case _:
            print("Opcion Invalida tiene que ser un numero de 1 al 6: ")