import re


PALABRAS_RESERVADAS = {
    "if", "then", "else", "while", "for", "def",
    "return", "int", "float", "string", "bool"
}

REGLAS = [
    ("COMENTARIO", r"//[^\n]*"),
    ("CADENA", r'"[^"\n]*"'),
    ("NUMERO_DECIMAL", r"[0-9]+\.[0-9]+"),
    ("NUMERO", r"[0-9]+"),
    ("OPERADOR_RELACIONAL", r">=|<=|==|!=|>|<"),
    ("ASIGNACION", r"="),
    ("OPERADOR_ARITMETICO", r"[+\-*/%]"),
    ("IDENTIFICADOR", r"[A-Za-z_][A-Za-z0-9_]*"),
    ("DELIMITADOR", r"[()\[\]{};,.]"),
    ("ESPACIO", r"\s+"),

    # Debe ser siempre la última regla
    ("ERROR_LEXICO", r".")
]

PATRON = re.compile(
    "|".join(
        f"(?P<{token}>{expresion})"
        for token, expresion in REGLAS
    )
)


def calcular_posicion(codigo, posicion):
    """Calcula la línea y la columna de un carácter."""

    linea = codigo.count("\n", 0, posicion) + 1

    ultimo_salto = codigo.rfind("\n", 0, posicion)

    columna = posicion - ultimo_salto

    return linea, columna


def analizar(codigo):
    tokens = []
    errores = []

    for coincidencia in PATRON.finditer(codigo):
        token = coincidencia.lastgroup
        lexema = coincidencia.group()
        posicion = coincidencia.start()

        # Ignorar espacios, tabulaciones y saltos de línea
        if token == "ESPACIO":
            continue

        # Diferenciar palabras reservadas de identificadores
        if token == "IDENTIFICADOR" and lexema in PALABRAS_RESERVADAS:
            token = "PALABRA_RESERVADA"

        if token == "ERROR_LEXICO":
            linea, columna = calcular_posicion(codigo, posicion)

            errores.append({
                "caracter": lexema,
                "linea": linea,
                "columna": columna
            })

        # El error también se incorpora a la secuencia
        tokens.append((token, lexema))

    return tokens, errores


def mostrar_resultado(tokens, errores):
    print("\nSECUENCIA DE TOKENS")
    print(f"{'TOKEN':<25} LEXEMA")
    print("-" * 40)

    for token, lexema in tokens:
        print(f"{token:<25} {lexema}")

    if errores:
        print("\nERRORES LÉXICOS")
        print(f"{'CARÁCTER':<15} {'LÍNEA':<10} COLUMNA")
        print("-" * 38)

        for error in errores:
            print(
                f"{error['caracter']:<15} "
                f"{error['linea']:<10} "
                f"{error['columna']}"
            )
    else:
        print("\nNo se encontraron errores léxicos.")


entrada = input("Ingrese una expresión: ")

tokens_encontrados, errores_encontrados = analizar(entrada)

mostrar_resultado(tokens_encontrados, errores_encontrados)