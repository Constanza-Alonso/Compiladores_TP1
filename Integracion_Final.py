import re
from pathlib import Path


PALABRAS_RESERVADAS = {
    "if", "then", "else", "while", "for", "def",
    "return", "int", "float", "string", "bool"
}

# Las reglas más específicas se ubican antes que las generales.
REGLAS = [
    ("ERROR_DECIMAL_MAL_FORMADO", r"[0-9]+(?:\.[0-9]+){2,}"),
    ("ERROR_IDENTIFICADOR_MAL_FORMADO", r"[0-9]+[A-Za-z_][A-Za-z0-9_]*"),
    ("COMENTARIO", r"//[^\n]*"),
    ("CADENA", r'"[^"\n]*"'),
    ("ERROR_CADENA_NO_CERRADA", r'"[^"\n]*(?=\n|$)'),
    ("NUMERO_DECIMAL", r"[0-9]+\.[0-9]+"),
    ("NUMERO_ENTERO", r"[0-9]+"),
    ("OPERADOR_RELACIONAL", r">=|<=|==|!=|>|<"),
    ("ASIGNACION", r"="),
    ("OPERADOR_ARITMETICO", r"[+\-*/%]"),
    ("IDENTIFICADOR", r"[A-Za-z_][A-Za-z0-9_]*"),
    ("DELIMITADOR", r"[()\[\]{};,.]"),
    ("ESPACIO", r"\s+"),
    ("ERROR_CARACTER_NO_RECONOCIDO", r"."),
]

PATRON = re.compile(
    "|".join(f"(?P<{tipo}>{regex})" for tipo, regex in REGLAS)
)


def calcular_posicion(codigo, indice):
    linea = codigo.count("\n", 0, indice) + 1
    ultimo_salto = codigo.rfind("\n", 0, indice)
    columna = indice - ultimo_salto
    return linea, columna


def analizar(codigo):
    tokens = []
    errores = []

    for coincidencia in PATRON.finditer(codigo):
        tipo = coincidencia.lastgroup
        lexema = coincidencia.group()

        if tipo == "ESPACIO":
            continue

        if tipo == "IDENTIFICADOR" and lexema in PALABRAS_RESERVADAS:
            tipo = "PALABRA_RESERVADA"

        linea, columna = calcular_posicion(codigo, coincidencia.start())
        elemento = {
            "tipo": tipo,
            "lexema": lexema,
            "linea": linea,
            "columna": columna,
        }

        if tipo.startswith("ERROR_"):
            errores.append(elemento)
        else:
            tokens.append(elemento)

    return tokens, errores


def cantidad_lineas(codigo):
    if not codigo:
        return 0
    return len(codigo.splitlines()) or 1


def mostrar_resumen(tokens, errores, codigo):
    print("\n========================================")
    print("          RESULTADO DEL ANALISIS")
    print("========================================")
    print(f"Tokens reconocidos: {len(tokens)}")
    print(f"Errores lexicos: {len(errores)}")
    print(f"Lineas analizadas: {cantidad_lineas(codigo)}")
    print("========================================")


def mostrar_tokens(tokens):
    print("\n========================================")
    print("             TABLA DE TOKENS")
    print("========================================")

    if not tokens:
        print("No hay tokens para mostrar.")
        return

    print(f"{'LINEA':<8}{'COLUMNA':<10}{'TOKEN':<25}LEXEMA")
    print("-" * 65)
    for token in tokens:
        print(
            f"{token['linea']:<8}"
            f"{token['columna']:<10}"
            f"{token['tipo']:<25}"
            f"{token['lexema']}"
        )


def mostrar_errores(errores):
    print("\n========================================")
    print("            ERRORES LEXICOS")
    print("========================================")

    if not errores:
        print("No se encontraron errores lexicos.")
        return

    for numero, error in enumerate(errores, start=1):
        descripcion = error["tipo"].removeprefix("ERROR_").replace("_", " ")
        print(f"Error {numero}")
        print(f"Tipo: {descripcion}")
        print(f"Lexema: {error['lexema']}")
        print(f"Linea: {error['linea']}")
        print(f"Columna: {error['columna']}")
        print("Accion: informar y continuar el analisis")
        print("-" * 40)


def mostrar_estadisticas(tokens, errores, codigo, origen):
    print("\n========================================")
    print("          ESTADISTICAS DEL ANALISIS")
    print("========================================")
    print(f"Origen: {origen}")
    print(f"Lineas analizadas: {cantidad_lineas(codigo)}")
    print(f"Tokens reconocidos: {len(tokens)}")
    print(f"Errores lexicos: {len(errores)}")

    conteo = {}
    for token in tokens:
        conteo[token["tipo"]] = conteo.get(token["tipo"], 0) + 1

    if conteo:
        print("\nTokens por tipo:")
        for tipo, cantidad in sorted(conteo.items()):
            print(f"{tipo:<25} {cantidad}")


def ingresar_cadena():
    print("\nIngrese una cadena para analizar:")
    return input()


def leer_archivo():
    nombre = input("Ingrese la ruta o nombre del archivo: ").strip()
    ruta = Path(nombre)

    try:
        contenido = ruta.read_text(encoding="utf-8")
        return contenido, str(ruta)
    except FileNotFoundError:
        print(f"Error: no se encontro el archivo {ruta}.")
    except OSError as error:
        print(f"No se pudo leer el archivo: {error}")

    return None, None


def mostrar_menu():
    print("\n========================================")
    print("             ANALIZADOR LEXICO")
    print("========================================")
    print("1. Ingresar cadena")
    print("2. Analizar archivo")
    print("3. Mostrar tokens")
    print("4. Mostrar errores")
    print("5. Mostrar estadisticas")
    print("6. Salir")


def main():
    codigo_actual = ""
    origen_actual = "Ninguno"
    tokens_actuales = []
    errores_actuales = []
    existe_analisis = False

    while True:
        mostrar_menu()
        opcion = input("Seleccione una opcion: ").strip()

        if opcion == "1":
            codigo_actual = ingresar_cadena()
            origen_actual = "Cadena ingresada por teclado"
            tokens_actuales, errores_actuales = analizar(codigo_actual)
            existe_analisis = True
            mostrar_resumen(tokens_actuales, errores_actuales, codigo_actual)

        elif opcion == "2":
            contenido, origen = leer_archivo()
            if contenido is not None:
                codigo_actual = contenido
                origen_actual = origen
                tokens_actuales, errores_actuales = analizar(codigo_actual)
                existe_analisis = True
                mostrar_resumen(tokens_actuales, errores_actuales, codigo_actual)

        elif opcion in {"3", "4", "5"} and not existe_analisis:
            print("Primero debe ingresar una cadena o analizar un archivo.")

        elif opcion == "3":
            mostrar_tokens(tokens_actuales)

        elif opcion == "4":
            mostrar_errores(errores_actuales)

        elif opcion == "5":
            mostrar_estadisticas(
                tokens_actuales,
                errores_actuales,
                codigo_actual,
                origen_actual,
            )

        elif opcion == "6":
            print("Analizador finalizado.")
            break

        else:
            print("Opcion invalida. Seleccione una opcion del 1 al 6.")


if __name__ == "__main__":
    main()
