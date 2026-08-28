import re
from pathlib import Path


PALABRAS_RESERVADAS = {
    "if", "then", "else", "while", "for", "def",
    "return", "int", "float", "string", "bool"
}

REGLAS = [
    ("COMENTARIO", r"//[^\n]*"),
    ("CADENA", r'"[^"\n]*"'),
    ("NUMERO_DECIMAL", r"[0-9]+\.[0-9]+"),
    ("NUMERO_ENTERO", r"[0-9]+"),
    ("OPERADOR_RELACIONAL", r">=|<=|==|!=|>|<"),
    ("ASIGNACION", r"="),
    ("OPERADOR_ARITMETICO", r"[+\-*/%]"),
    ("IDENTIFICADOR", r"[A-Za-z_][A-Za-z0-9_]*"),
    ("DELIMITADOR", r"[()\[\]{};,.]"),
    ("ESPACIO", r"\s+"),
    ("ERROR_LEXICO", r"."),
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
        token = {
            "linea": linea,
            "columna": columna,
            "tipo": tipo,
            "lexema": lexema,
        }
        tokens.append(token)

        if tipo == "ERROR_LEXICO":
            errores.append(token)

    return tokens, errores


def mostrar_resultado(tokens, errores):
    print(f"{'LINEA':<8}{'COLUMNA':<10}{'TOKEN':<25}LEXEMA")
    print("-" * 65)

    for token in tokens:
        print(
            f"{token['linea']:<8}"
            f"{token['columna']:<10}"
            f"{token['tipo']:<25}"
            f"{token['lexema']}"
        )

    print(f"\nCantidad total de tokens reconocidos: {len(tokens)}")

    if errores:
        print(f"Cantidad de errores lexicos: {len(errores)}")
        for error in errores:
            print(
                f"Caracter no reconocido {error['lexema']!r}: "
                f"linea {error['linea']}, columna {error['columna']}"
            )
    else:
        print("No se encontraron errores lexicos.")


def main():
    ruta = Path(__file__).with_name("programa_integral.txt")

    try:
        codigo = ruta.read_text(encoding="utf-8")
    except FileNotFoundError:
        print(f"Error: no se encontro el archivo {ruta.name}.")
        return
    except OSError as error:
        print(f"No se pudo leer el archivo: {error}")
        return

    tokens, errores = analizar(codigo)
    mostrar_resultado(tokens, errores)


if __name__ == "__main__":
    main()
"""
Explicación del resultado
int, float e if inicialmente coinciden con el patrón de identificador, pero luego se comprueba que pertenecen al conjunto de palabras reservadas.
>= se reconoce como un único OPERADOR_RELACIONAL. Los operadores largos se colocaron antes que > y < para aplicar la coincidencia válida más larga.
+ se reconoce como OPERADOR_ARITMETICO.
25, 18 y 1 cumplen [0-9]+, por lo que son NUMERO_ENTERO.
1.83 cumple [0-9]+\.[0-9]+, por lo que es NUMERO_DECIMAL.
// Fin del programa se conserva como un token COMENTARIO.
Los espacios y saltos de línea se ignoran como tokens, pero se consideran al calcular las posiciones.
La línea 3 está vacía, por eso el if aparece en la línea 4.
La instrucción de la línea 5 tiene cuatro espacios iniciales, por eso edad comienza en la columna 5.
Se reconocieron 23 tokens en total.
El programa solo realiza análisis léxico; no determina si la estructura del if es sintácticamente correcta.
"""

