def mostrar_menu():
    print("========== MENÚ PRINCIPAL ==========")
    print("1. Unidades por tipo de arreglo")
    print("2. Búsqueda de arreglos por rango de precio")
    print("3. Actualizar precio de arreglo")
    print("4. Agregar arreglo")
    print("5. Eliminar arreglo")
    print("6. Salir")
    print("=====================================")




def leer_opcion():
    while True:
        try:
            opcion = int(input("Ingrese opción : "))
            if opcion >= 1 and opcion <=6:
                return opcion
            print("Debe seleccionar una opción válida")
        except ValueError:
            print("Debe seleccionar una opción válida")

def buscar_codigo (codigo, arreglos):
    codigo = codigo.strip().upper()
    if codigo in arreglos:
        return True
    return False

def unidades_tipo(tipo, arreglos, bodega):
    tipo=tipo.strip().lower()
    total_unidades= 0
    for codigo in arreglos:
        tipo_arreglo = arreglos[codigo][1].strip().lower()
        if tipo_arreglo == tipo:
            unidades= bodega[codigo][1]
            total_unidades = total_unidades + unidades
    print("El total de unidades disponibles es:", total_unidades)

def busqueda_precio (p_min, p_max, arreglos, bodega):
    encontrados= []
    for codigo in bodega:
        precio = bodega[codigo][0]
        unidades = bodega[codigo][1]
        if (
            precio >= p_min
            and precio <= p_max
            and unidades != 0
        ):
            nombre = arreglos[codigo][0]
            
            encontrados.append(
                nombre + "--" + codigo
            )
    encontrados.sort(key=str.lower)
    if len(encontrados) > 0:
        print("Los arreglos encontrados son:", encontrados)
    else:
        print("No hay arreglos en ese rango de precios")

def actualizar_precio(
        codigo,
        nuevo_precio,
        arreglos,
        bodega
):
    codigo= codigo.strip().upper()
    if buscar_codigo(codigo, arreglos):
        bodega[codigo][0] = nuevo_precio
        return True
    return False

def validar_codigo(codigo):
    if codigo.strip() != "":
        return True
    return False

def validar_nombre(nombre):
    if nombre.strip() != "":
        return True
    return False

def validar_tipo(tipo):
    if tipo.strip() != "":
        return True
    return False

def validar_color_principal(color_principal):
    if color_principal.strip() != "":
        return True
    return False

def validar_tamano(tamano):
    tamano = tamano.strip().upper()
    if(
        tamano =="S"
        or tamano == "M"
        or tamano == "L"
    ):
        return True
    return False

def validar_incluye_tarjeta(incluye_tarjeta):
    incluye_tarjeta = incluye_tarjeta.strip().lower()
    if (
        incluye_tarjeta =="s"
        or incluye_tarjeta =="n"
    ):
        return True
    return False

def validar_temporada(temporada):
    if temporada.strip() != "":
        return True
    return False

def validar_precio(precio):
    if precio > 0:
        return True
    return False

def validar_unidades(unidad):
    if unidad >= 0:
        return True
    return False
    
def agregar_arreglo(
        codigo,
        nombre,
        tipo,
        color_principal,
        tamano,
        incluye_tarjeta,
        temporada,
        precio,
        unidades,
        arreglos,
        bodega
):
    codigo = codigo.strip().upper()
    if buscar_codigo(codigo, arreglos):
        return False
    arreglos[codigo] = [
        nombre.strip(),
        tipo.strip(),
        color_principal.strip(),
        tamano.strip().upper(),
        incluye_tarjeta,
        temporada.strip()
    ]
    
    bodega[codigo] = [
        precio,
        unidades,
    ]
    return True

def eliminar_arreglo(
        codigo,
        arreglos,
        bodega
):
    codigo= codigo.strip().upper()
    if buscar_codigo(codigo, arreglos):
        del arreglos[codigo]
        del bodega[codigo]
        return True
    return False

def main():
    arreglos = {
        "FL01": [
            "Ramo Primavera",
            "ramo",
            "rosado",
            "M",
            True,
            "primavera"
        ],
        "FL02": [
            "Caja Elegante",
            "caja",
            "blanco",
            "L",
            True,
            "todo año"
        ],
        "FL03": [
            "Ramo solar",
            "ramo",
            "amarillo",
            "S",
            False,
            "Verano"
        ],
        "FL04": [
            "Centro Mesa",
            "centro",
            "rojo",
            "M",
            True,
            "todo año"
        ],
        "FL05": [
            "Ramo bosque",
            "ramo",
            "verde",
            "L",
            False,
            "otoño"
        ],
        "FL06": [
            "Caja Noche",
            "caja",
            "morado",
            "M",
            True,
            "invierno"
        ]    
    }
    bodega = {
        "FL01": [14990, 8],
        "FL02": [29990, 3],
        "FL03": [9990, 12],
        "FL04": [24990, 5],
        "FL05": [19990, 0],
        "FL06": [22990, 6]
    }
    while True:
        mostrar_menu()
        opcion= leer_opcion()

        if opcion ==1:
            tipo = input(
                "Ingrese tipo de arreglo a consultar: "
            )
            
            unidades_tipo(
                tipo,
                arreglos,
                bodega,
            )
        
        elif opcion == 2:
            while True:
                try:
                    precio_minimo = int(
                        input("Ingrese precio minimo: ")
                    )
                    precio_maximo = int(
                        input("Ingrese precio maximo: ")
                    )
                    if (
                        precio_minimo >= 0
                        and precio_maximo >= 0
                        and precio_minimo <= precio_maximo
                    ):
                        break
                    print( 
                    "El precio mínimo debe ser mayor o igual "
                    "a cero y menor o igual al precio maximo"
                    )
                except ValueError:
                    print("Debe ingresar valores enteros")
            
            busqueda_precio(
                precio_minimo,
                precio_maximo,
                arreglos,
                bodega
            )
        
        elif opcion == 3:
            continuar = "s"

            codigo = input(
                "Ingrese codigo del arreglo: "
            ).strip().upper()
            
            while True:
                try:
                    nuevo_precio = int(
                        input("Ingrese nuevo precio")
                    )

                    if nuevo_precio > 0:
                        break
                    print(
                        "El nuevo precio debe ser "
                        "un entero positivo"
                    )
                
                except ValueError:
                    print(
                        "El nuevo precio debe ser "
                        "un entero positivo"
                    )
            
            resultado = actualizar_precio(
                codigo,
                nuevo_precio,
                arreglos,
                bodega
            )
            if resultado:
                print("Precio actualizado")
            else:
                print("El codigo no existe")
           
            while True:
                continuar = input(
                    "¿Desea actualizar otro precio (s/n)?: "
                ).strip().lower()

                if(
                    continuar =="s"
                    or continuar =="n"
                ): break

                print("Debe ingresar s o n")

        elif opcion ==4:

            codigo = input(
                "Ingrese codigo del arreglo: "
            ).strip().lower()
            
            nombre= input(
                "Ingrese nombre:"
            )

            tipo= input(
                "Ingrese tipo: "
            )
            
            color_principal = input(
                "Ingrese color principal: "
            )

            tamano = input(
                "Ingrese tamaño (S/M/L): "
            ).strip().lower()

            incluye_tarjeta_texto = input(
                "¿Incluye tarejeta? (s/n): "
            ).strip().lower()

            temporada = input(
                "Ingrese temporada: "
            )

            precio_valido= True
            unidades_validas= True

            try:
                precio= int(
                    input("Ingrese precio: ")
                )
            except ValueError:
                precio = 0
                precio_valido = False
            try:
                unidades = int(
                    input("Ingrese unidades: ")
                )
            except ValueError:
                unidades = -1
                unidades_validas = False
            
            todos_validos = True

            if not validar_temporada(codigo):
                print(
                    "Error el codigo no puede estar vacío"
                )
                todos_validos = False
            elif buscar_codigo(codigo, arreglos):
                print(
                    "Error: el codigo ya existe"
                )
                todos_validos= False
            if not validar_nombre(nombre):
                print(
                    "Error: el nombre no puede estar vacío"
                )
                todos_validos = False
            if not validar_tipo(tipo):
                print(
                    "Error: el tipo no puede estar vacio"
                )
                todos_validos = False
            if not validar_color_principal(
                color_principal
            ):
                print(
                    "Error: el color principal"
                    "no puede estar vacío"
                )
                todos_validos = False
            if not validar_tamano(tamano):
                print(
                    "Error: el tamaño no puede estar vacío"
                )
                todos_validos = False
            if not validar_incluye_tarjeta(
                incluye_tarjeta_texto
            ):
                print(
                    "Error: debe ingresar s o n"
                    "en incluye tarjeta"
                )
                todos_validos = False
            if not validar_temporada(temporada):
                print(
                    "Error: la temporada no puede estar vacía"
                )
                todos_validos = False
            if(
                not precio_valido
                or not validar_precio
            ):
                print(
                    "Error: el precio debe ser "
                    "un entero mayor que cero"
                )
                todos_validos = False
            if(
                not unidades_validas
                or not validar_unidades(unidades)
            ):
                print(
                    "Error: las unidades deben ser un entero"
                    "mayor o igual a cero"
                )
                todos_validos = False
            if todos_validos:
                if incluye_tarjeta_texto =="s":
                    incluye_tarjeta= True
                else:
                    incluye_tarjeta= False
                
                resultado = agregar_arreglo(
                    codigo,
                    nombre,
                    tipo,
                    color_principal,
                    tamano,
                    incluye_tarjeta,
                    temporada,
                    precio,
                    unidades,
                    arreglos,
                    bodega
                )
                if resultado:
                    print("Arreglo agregado")
                else:
                    print("El codigo ya existe")
            else:
                print("El arreglo no fue registrado")

        elif opcion == 5:

            codigo= input(
                "Ingrese codigo del arreglo "
                "que deseas eliminar"
            ).strip().upper()

            resultado= eliminar_arreglo(
                codigo,
                arreglos,
                bodega
            )

            if resultado:
                print("Arreglo eliminado")
            else:
                print("El codigo no existe")

        elif opcion == 6:
            print("Programa finalizado. ")
            break

main()

            
       
        
            
