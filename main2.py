# ============================
#   CONFIGURACIÓN DE COLORES
# ============================

RESET = "\033[0m"
VERDE = "\033[92m"
ROJO = "\033[91m"
CYAN = "\033[96m"
AMARILLO = "\033[93m"
MAGENTA = "\033[95m"
BLANCO = "\033[97m"

# ============================
#   CONSTANTES DEL SISTEMA
# ============================

FILAS = 5
ASIENTOS_POR_FILA = 10
TOTAL_ASIENTOS = FILAS * ASIENTOS_POR_FILA
IVA = 0.19

# ============================
#   FUNCIONES PRINCIPALES
# ============================

def inicializar_sala():
    return [[0] * ASIENTOS_POR_FILA for _ in range(FILAS)]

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

# ============================
#   SALA PRO (GRÁFICA)
# ============================

def mostrar_sala(sala):
    disponibles, vendidos = obtener_estado_sala(sala)

    print(f"\n{CYAN}╔══════════════════════════════════════╗{RESET}")
    print(f"{CYAN}║         ESTADO DE LA SALA           ║{RESET}")
    print(f"{CYAN}╚══════════════════════════════════════╝{RESET}")

    print("      ", end="")
    for n in range(1, 11):
        print(f"{AMARILLO}{n:>3}{RESET}", end="")
    print()

    print(f"    {MAGENTA}┌" + "───" * 10 + "┐" + RESET)

    for f in range(FILAS):
        print(f" {AMARILLO}F{f+1}{RESET} {MAGENTA}│{RESET}", end="")
        for estado in sala[f]:
            if estado == 0:
                print(f"  {VERDE}D{RESET}", end="")
            elif estado == 1:
                print(f"  {ROJO}V{RESET}", end="")
        print(f" {MAGENTA}│{RESET}")

    print(f"    {MAGENTA}└" + "───" * 10 + "┘" + RESET)

    print(f"\n   {VERDE}Disponibles: {disponibles}{RESET} | {ROJO}Vendidos: {vendidos}{RESET}")
    print(f"   {CYAN}Capacidad total: {TOTAL_ASIENTOS} asientos{RESET}\n")

# ============================
#   VENTA Y DEVOLUCIÓN
# ============================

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
    penalidad = calcular_penalidad(precio_base)

    sala[indice_fila][indice_asiento] = 0

    return penalidad, ""

# ============================
#   MENÚ PRINCIPAL PRO
# ============================

def menu_principal():
    sala_cine = inicializar_sala()
    ingreso_neto = 0
    total_ventas = 0
    total_penalidades = 0
    opcion = 0

    while opcion != 4:
        print(f"\n{CYAN}╔══════════════════════════════════════╗{RESET}")
        print(f"{CYAN}║            MENÚ CINE FULL            ║{RESET}")
        print(f"{CYAN}╚══════════════════════════════════════╝{RESET}")

        print(f"{AMARILLO}  1.{RESET} Venta de Asiento")
        print(f"{AMARILLO}  2.{RESET} Devolución de Asiento")
        print(f"{AMARILLO}  3.{RESET} Mostrar Estado de la Sala")
        print(f"{AMARILLO}  4.{RESET} Salir")

        try:
            opcion = int(input("Seleccione una opción: "))
        except ValueError:
            print(f"{ROJO}Error: debe ingresar un número del 1 al 4.{RESET}")
            continue

        # ============================
        #   OPCIÓN 1: VENTA
        # ============================

        if opcion == 1:
            print(f"\n{CYAN}--- VENTA DE ENTRADAS ---{RESET}")

            if sala_esta_llena(sala_cine):
                print(f"{ROJO}La sala está llena.{RESET}")
                mostrar_sala(sala_cine)
                continue

            try:
                f = int(input("Fila (1-5): "))
                a = int(input("Asiento (1-10): "))
            except ValueError:
                print(f"{ROJO}Error: debe ingresar números enteros.{RESET}")
                continue

            precio_venta, msg = vender_asiento(sala_cine, f, a)

            if precio_venta > 0:
                ingreso_neto += precio_venta
                total_ventas += precio_venta
                precio_con_iva = obtener_precio_con_iva(f)
                print(f"{VERDE}Venta exitosa F{f}-A{a}.{RESET}")
                print(f"  Precio: ${precio_venta:,.0f} | Total con IVA: ${precio_con_iva:,.0f}")
            else:
                print(f"{ROJO}Error: {msg}{RESET}")

        # ============================
        #   OPCIÓN 2: DEVOLUCIÓN
        # ============================

        elif opcion == 2:
            print(f"\n{CYAN}--- DEVOLUCIÓN DE ASIENTO ---{RESET}")

            if sala_sin_vendidos(sala_cine):
                print(f"{ROJO}No hay asientos vendidos para devolver.{RESET}")
                continue

            try:
                f = int(input("Fila (1-5): "))
                a = int(input("Asiento (1-10): "))
            except ValueError:
                print(f"{ROJO}Error: debe ingresar números enteros.{RESET}")
                continue

            resultado, msg = devolver_asiento(sala_cine, f, a)

            if resultado > 0:
                total_penalidades += resultado
                ingreso_neto -= resultado
                print(f"{AMARILLO}Devolución procesada F{f}-A{a}.{RESET}")
                print(f"  Penalidad aplicada: ${resultado:,.1f}")
            else:
                print(f"{ROJO}Error: {msg}{RESET}")

        # ============================
        #   OPCIÓN 3: MOSTRAR SALA
        # ============================

        elif opcion == 3:
            mostrar_sala(sala_cine)

        # ============================
        #   OPCIÓN 4: SALIR
        # ============================

        elif opcion == 4:
            print(f"\n{CYAN}Gracias por usar Cine Full. ¡Hasta pronto!{RESET}")

        else:
            print(f"{ROJO}Opción inválida.{RESET}")

# ============================
#   EJECUCIÓN DEL PROGRAMA
# ============================

if __name__ == "__main__":
    menu_principal()