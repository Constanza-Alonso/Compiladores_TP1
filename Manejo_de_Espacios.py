import re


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
    ("ERROR_LEXICO", r".")
]

PATRON = re.compile(
    "|".join(
        f"(?P<{token}>{expresion})"
        for token, expresion in REGLAS
    )
)


def analizar(codigo):
    tokens = []

    for coincidencia in PATRON.finditer(codigo):
        token = coincidencia.lastgroup
        lexema = coincidencia.group()

        # Los espacios, tabulaciones y saltos de línea no se guardan
        if token == "ESPACIO":
            continue

        tokens.append((token, lexema))

    return tokens


def mostrar_tokens(tokens):
    print(f"{'TOKEN':<25} LEXEMA")
    print("-" * 40)

    for token, lexema in tokens:
        print(f"{token:<25} {lexema}")


entrada = input("Ingrese una expresión: ")

resultado = analizar(entrada)

mostrar_tokens(resultado)