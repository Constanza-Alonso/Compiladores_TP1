import re


PALABRAS_RESERVADAS = {
    "if", "then", "else", "while", "for", "def",
    "return", "int", "float", "string", "bool"
}

# El orden es importante: primero se reconocen
# los elementos más específicos.
REGLAS = [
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


def analizar_lexicamente(cadena):
    """Recorre la cadena y devuelve los tokens encontrados."""

    resultado = []

    for coincidencia in PATRON.finditer(cadena):
        token = coincidencia.lastgroup
        lexema = coincidencia.group()

        # Los espacios separan lexemas, pero no se muestran
        if token == "ESPACIO":
            continue

        # Comprueba si el identificador es una palabra reservada
        if token == "IDENTIFICADOR" and lexema in PALABRAS_RESERVADAS:
            token = "PALABRA_RESERVADA"

        resultado.append((token, lexema))

    return resultado


def mostrar_resultado(tokens):
    print(f"{'TOKEN':<25} LEXEMA")
    print("-" * 40)

    for token, lexema in tokens:
        print(f"{token:<25} {lexema}")


# Programa principal
if __name__ == "__main__":
    entrada = input("Ingrese una cadena: ")

    tokens_encontrados = analizar_lexicamente(entrada)

    mostrar_resultado(tokens_encontrados)