# Analizador léxico en italiano. No requiere importaciones.
palabras_reservadas = {
    "stampa": "Imprimir mensaje",
    "leggi": "Capturar datos",
    "intero": "Tipo entero",
    "decimale": "Tipo flotante",
    "stringa": "Tipo cadena",
}
operadores = {"+": "Suma", "-": "Resta", "*": "Multiplicación",
              "/": "División", "=": "Asignación"}
simbolos = {"(": "Apertura", ")": "Cierre", ";": "Fin de instrucción"}


# Determina si el carácter puede formar parte de un identificador.
def es_letra(c):
    return "a" <= c <= "z" or "A" <= c <= "Z"


# Distingue los dígitos del 0 al 9.
def es_numero(c):
    return "0" <= c <= "9"


# Muestra un lexema y su clasificación en dos columnas.
def mostrar_token(token, tipo):
    print(f"{token:<23} {tipo}")


# Recorre el código, clasifica sus lexemas y cuenta los errores.
def analizar(codigo):
    i = errores = 0
    print("\nRESULTADO DEL ANÁLISIS LÉXICO")
    mostrar_token("LEXEMA", "CLASIFICACIÓN")
    while i < len(codigo):
        c = codigo[i]
        inicio = i
        if c in " \n\t\r":
            i += 1
        elif es_letra(c) or c == "_":
            i += 1
            while i < len(codigo) and (
                es_letra(codigo[i]) or es_numero(codigo[i]) or codigo[i] == "_"
            ):
                i += 1
            lexema = codigo[inicio:i]
            if lexema in palabras_reservadas:
                mostrar_token(lexema, "Reservada: " + palabras_reservadas[lexema])
            else:
                mostrar_token(lexema, "Identificador")
        elif es_numero(c):
            i += 1
            while i < len(codigo) and es_numero(codigo[i]):
                i += 1
            tipo = "Entero"
            if i + 1 < len(codigo) and codigo[i] == "." and es_numero(codigo[i + 1]):
                tipo = "Flotante"
                i += 2
                while i < len(codigo) and es_numero(codigo[i]):
                    i += 1
            mostrar_token(codigo[inicio:i], tipo)
        elif c == '"':
            mostrar_token(c, "Comillas de apertura")
            i += 1
            inicio = i
            while i < len(codigo) and codigo[i] not in '"\n':
                i += 1
            if i < len(codigo) and codigo[i] == '"':
                mostrar_token(codigo[inicio:i], "Cadena de caracteres")
                mostrar_token('"', "Comillas de cierre")
                i += 1
            else:
                mostrar_token(codigo[inicio:i], "Error: cadena sin cerrar")
                errores += 1
        elif c in operadores:
            mostrar_token(c, "Operador: " + operadores[c])
            i += 1
        elif c in simbolos:
            mostrar_token(c, "Símbolo: " + simbolos[c])
            i += 1
        else:
            mostrar_token(c, "Error: carácter no válido")
            errores += 1
            i += 1
    print(f"Errores léxicos: {errores}")
    return errores


# Lee instrucciones hasta FIN y permite analizar más de una entrada.
def principal():
    while True:
        print("\n1. Analizar código")
        print("2. Salir")
        opcion = input("Selecciona una opción: ")
        if opcion == "1":
            print("Escribe las instrucciones. Termina con FIN.")
            lineas = []
            while True:
                linea = input()
                if linea == "FIN":
                    break
                lineas.append(linea)
            analizar("\n".join(lineas))
        elif opcion == "2":
            print("Programa finalizado.")
            break
        else:
            print("Opción incorrecta.")


if __name__ == "__main__":
    principal()
