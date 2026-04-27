FILAS = 5
ASIENTOS_POR_FILA = 10
TOTAL_ASIENTOS = FILAS * ASIENTOS_POR_FILA
IVA = 0.19

def inicializar_sala():
    sala = [[0] * ASIENTOS_POR_FILA for _ in range(FILAS)]
    return sala

def obtener_precio(fila):
    if fila in (1, 2):
        return 8000
    elif fila in (3, 4):
        return 6000
    elif fila == 5:
        return 4000
    return 0

def obtener_precio_con_iva(fila):
    precio = obtener_precio(fila)
    return precio + (precio * IVA)

def calcular_penalidad(precio):
    return precio * 0.20

def validar_asiento(sala, fila, asiento):
    if not isinstance(fila, int) or not isinstance(asiento, int):
        return 0, "Fila y asiento deben ser números enteros"
    if fila < 1 or fila > 5:
        return 0, f"Fila inválida. Debe estar entre 1 y 5 (ingresado: {fila})"
    if asiento < 1 or asiento > 10:
        return 0, f"Asiento inválido. Debe estar entre 1 y 10 (ingresado: {asiento})"
    return 1, ""

def validar_estado_asiento(estado_actual, operacion):
    if operacion == "vender":
        if estado_actual == 0:
            return (True, "")
        elif estado_actual == 1:
            return (False, "Asiento ya vendido")
        return (False, "Estado inválido")
    elif operacion == "devolver":
        if estado_actual == 1:
            return (True, "")
        elif estado_actual == 0:
            return (False, "Asiento no está vendido")
        return (False, "Estado inválido")
    return (False, "Operación inválida")

def obtener_estado_sala(sala):
    disponibles = 0
    vendidos = 0
    for fila in sala:
        for estado in fila:
            if estado == 0:
                disponibles += 1
            elif estado == 1:
                vendidos += 1
    return disponibles, vendidos

def sala_esta_llena(sala):
    disponibles, _ = obtener_estado_sala(sala)
    return disponibles == 0

def sala_sin_vendidos(sala):
    _, vendidos = obtener_estado_sala(sala)
    return vendidos == 0

def validar_integridad_sala(sala):
    for f in range(FILAS):
        for a in range(ASIENTOS_POR_FILA):
            if sala[f][a] not in (0, 1):
                return False, f"Estado inválido en F{f+1}-A{a+1}: {sala[f][a]}"
    return True, ""

def mostrar_sala(sala):
    disponibles, vendidos = obtener_estado_sala(sala)
    print("\n--- Estado de la Sala ---")
    print("     1  2  3  4  5  6  7  8  9  10")
    print("   +" + "-" * 32 + "+")
    for f in range(FILAS):
        print(f" F{f+1} |", end="")
        for estado in sala[f]:
            if estado == 0:
                print(" D", end="")
            elif estado == 1:
                print(" V", end="")
            else:
                print(" ?", end="")
        print(" |")
    print("   +" + "-" * 32 + "+")
    print(f"\n   Disponibles: {disponibles} | Vendidos: {vendidos}")
    print(f"   Capacidad total: {TOTAL_ASIENTOS} asientos")

def vender_asiento(sala, fila, asiento):
    es_valido, msg_error = validar_asiento(sala, fila, asiento)
    if not es_valido:
        return 0, msg_error

    indice_fila = fila - 1
    indice_asiento = asiento - 1
    estado_actual = sala[indice_fila][indice_asiento]

    es_valido_estado, msg_error_estado = validar_estado_asiento(estado_actual, "vender")
    if not es_valido_estado:
        return 0, f"No se puede vender. {msg_error_estado}"

    if sala_esta_llena(sala):
        return 0, "La sala está llena"

    sala[indice_fila][indice_asiento] = 1
    precio = obtener_precio(fila)

    return precio, ""

def devolver_asiento(sala, fila, asiento):
    es_valido, msg_error = validar_asiento(sala, fila, asiento)
    if not es_valido:
        return 0, msg_error

    indice_fila = fila - 1
    indice_asiento = asiento - 1
    estado_actual = sala[indice_fila][indice_asiento]

    es_valido_estado, msg_error_estado = validar_estado_asiento(estado_actual, "devolver")
    if not es_valido_estado:
        return 0, f"No se puede procesar. {msg_error_estado}"

    precio_base = obtener_precio(fila)
    sala[indice_fila][indice_asiento] = 0
    penalidad = calcular_penalidad(precio_base)

    return penalidad, ""

def menu_principal():
    sala_cine = inicializar_sala()
    ingreso_neto = 0
    total_ventas = 0
    total_devoluciones = 0
    total_penalidades = 0
    contador_intentos_fallidos = {"venta": 0, "devolucion": 0}
    opcion = 0

    while opcion != 4:
        print("\n==============================")
        print("  Menú: Cine Full               )")
        print("================================")
        print("1. Venta de Asiento.")
        print("2. Recolección/Devolución de Asiento.")
        print("3. Mostrar Estado de la Sala.")
        print("4. Salir.")

        try:
            opcion = int(input("¿Cuál es su opción? "))
        except ValueError:
            print("Error: Opción no válida. Debe ingresar un número (1-4).")
            continue

        if opcion == 1:
            print("\n--- VENTA DE ENTRADAS ---")

            if sala_esta_llena(sala_cine):
                print("La sala está llena. No hay asientos disponibles.")
                mostrar_sala(sala_cine)
                continue

            f = 0
            a = 0
            while True:
                try:
                    f = int(input("Ingrese el número de Fila (1-5): "))
                    es_valido_f, msg_f = validar_asiento(sala_cine, f, 1)
                    if not es_valido_f:
                        print(f"Fila inválida. {msg_f} Intente de nuevo.")
                        continue
                    break
                except ValueError:
                    print("Error: Fila debe ser número entero. Intente de nuevo.")

            while True:
                try:
                    a = int(input("Ingrese el número de Asiento (1-10): "))
                    es_valido_a, msg_a = validar_asiento(sala_cine, 1, a)
                    if not es_valido_a:
                        print(f"Asiento inválido. {msg_a} Intente de nuevo.")
                        continue
                    break
                except ValueError:
                    print("Error: Asiento debe ser número entero. Intente de nuevo.")

            precio_venta, msg = vender_asiento(sala_cine, f, a)

            if precio_venta > 0:
                ingreso_neto += precio_venta
                total_ventas += precio_venta
                precio_con_iva = obtener_precio_con_iva(f)
                print(f"Venta exitosa. Asiento F{f}-A{a} vendido.")
                print(f"  Precio base: ${precio_venta:,.0f} | Total (con IVA): ${precio_con_iva:,.0f}")
            else:
                print(f"Error en la venta. {msg}")

        elif opcion == 2:
            print("\n--- RECOLECCIÓN/DEVOLUCIÓN ---")

            if sala_sin_vendidos(sala_cine):
                print("No hay ventas realizadas para devolver.")
                continue

            f = 0
            a = 0
            while True:
                try:
                    f = int(input("Ingrese el número de Fila (1-5): "))
                    es_valido_f, msg_f = validar_asiento(sala_cine, f, 1)
                    if not es_valido_f:
                        print(f"Fila inválida. {msg_f} Intente de nuevo.")
                        continue
                    break
                except ValueError:
                    print("Error: Fila debe ser número entero. Intente de nuevo.")

            while True:
                try:
                    a = int(input("Ingrese el número de Asiento (1-10): "))
                    es_valido_a, msg_a = validar_asiento(sala_cine, 1, a)
                    if not es_valido_a:
                        print(f"Asiento inválido. {msg_a} Intente de nuevo.")
                        continue
                    break
                except ValueError:
                    print("Error: Asiento debe ser número entero. Intente de nuevo.")

            resultado, msg = devolver_asiento(sala_cine, f, a)

            if resultado > 0:
                total_penalidades += resultado
                ingreso_neto -= resultado
                print(f"Devolución procesada para F{f}-A{a}.")
                print(f"  Penalidad (20%): ${resultado:,.1f}")
            else:
                print(f"Error. {msg}")

        elif opcion == 3:
            es_valido, msg = validar_integridad_sala(sala_cine)
            if not es_valido:
                print(f"Error de integridad: {msg}")
            mostrar_sala(sala_cine)

        elif opcion == 4:
            print("\n--- RESUMEN DEL DÍA ---")
            print("=" * 35)
            print(f"Ingreso Total Bruto:     ${total_ventas:,.0f}")
            print(f"Devoluciones:          ${total_devoluciones:,.0f}")
            print(f"Ingreso Total Neto:     ${ingreso_neto:,.0f}")
            print(f"Total Penalidades:      ${total_penalidades:,.1f}")
            print("-" * 35)
            print(f"Intentos fallidos - Ventas: {contador_intentos_fallidos['venta']}")
            print(f"Intentos fallidos - Devoluciones: {contador_intentos_fallidos['devolucion']}")
            print("=" * 35)
            print("¡Gracias por usar el sistema!")

        else:
            print("Opción no reconocida. Debe ingresar un número del 1 al 4.")

if __name__ == "__main__":
    menu_principal()