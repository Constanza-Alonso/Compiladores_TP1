import re


PALABRAS_RESERVADAS = {
    "if", "then", "else", "while", "for", "def",
    "return", "int", "float", "string", "bool"
}


REGLAS = [
    # Los tokens más específicos deben aparecer primero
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
    ("ERROR_LEXICO", r".")
]


PATRON = re.compile(
    "|".join(
        f"(?P<{token}>{expresion})"
        for token, expresion in REGLAS
    )
)


def calcular_linea_columna(codigo, posicion):
    """Calcula la línea y columna a partir de una posición."""

    linea = codigo.count("\n", 0, posicion) + 1

    ultimo_salto = codigo.rfind("\n", 0, posicion)

    columna = posicion - ultimo_salto

    return linea, columna


def analizar(codigo):
    tokens = []

    for coincidencia in PATRON.finditer(codigo):
        tipo = coincidencia.lastgroup
        lexema = coincidencia.group()
        posicion = coincidencia.start()

        # No guardar espacios, tabulaciones ni saltos de línea
        if tipo == "ESPACIO":
            continue

        # Diferenciar palabras reservadas de identificadores
        if tipo == "IDENTIFICADOR" and lexema in PALABRAS_RESERVADAS:
            tipo = "PALABRA_RESERVADA"

        linea, columna = calcular_linea_columna(
            codigo,
            posicion
        )

        token = {
            "tipo": tipo,
            "lexema": lexema,
            "linea": linea,
            "columna": columna
        }

        tokens.append(token)

    return tokens


def mostrar_tokens(tokens):
    print()
    print(
        f"{'LÍNEA':<8}"
        f"{'COLUMNA':<10}"
        f"{'TOKEN':<25}"
        f"LEXEMA"
    )
    print("-" * 58)

    for token in tokens:
        print(
            f"{token['linea']:<8}"
            f"{token['columna']:<10}"
            f"{token['tipo']:<25}"
            f"{token['lexema']}"
        )


def ingresar_codigo():
    lineas = []

    print("Ingrese el código.")
    print("Escriba FIN en una línea separada para terminar:\n")

    while True:
        linea = input()

        if linea == "FIN":
            break

        lineas.append(linea)

    return "\n".join(lineas)


codigo_fuente = ingresar_codigo()

tokens_encontrados = analizar(codigo_fuente)

mostrar_tokens(tokens_encontrados)