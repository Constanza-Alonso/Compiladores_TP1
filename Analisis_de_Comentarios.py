import re


REGLAS = [
    # Debe aparecer antes del operador /
    ("COMENTARIO", r'//[^\n]*'),

    ("CADENA", r'"[^"\n]*"'),
    ("NUMERO_DECIMAL", r'[0-9]+\.[0-9]+'),
    ("NUMERO", r'[0-9]+'),
    ("OPERADOR_RELACIONAL", r'>=|<=|==|!=|>|<'),
    ("ASIGNACION", r'='),
    ("OPERADOR_ARITMETICO", r'[+\-*/%]'),
    ("IDENTIFICADOR", r'[A-Za-z_][A-Za-z0-9_]*'),
    ("DELIMITADOR", r'[()\[\]{};,.]'),
    ("ESPACIO", r'\s+'),
    ("ERROR_LEXICO", r'.')
]

PATRON = re.compile(
    "|".join(
        f"(?P<{token}>{expresion})"
        for token, expresion in REGLAS
    )
)


def analizar(codigo, descartar_comentarios=False):
    tokens = []

    for coincidencia in PATRON.finditer(codigo):
        token = coincidencia.lastgroup
        lexema = coincidencia.group()

        # Ignorar espacios
        if token == "ESPACIO":
            continue

        # Opcionalmente, ignorar comentarios
        if token == "COMENTARIO" and descartar_comentarios:
            continue

        tokens.append((token, lexema))

    return tokens


def mostrar_tokens(tokens):
    print(f"{'TOKEN':<25} LEXEMA")
    print("-" * 45)

    for token, lexema in tokens:
        print(f"{token:<25} {lexema}")


entrada = input("Ingrese una cadena: ")

resultado = analizar(
    entrada,
    descartar_comentarios=False
)

mostrar_tokens(resultado)