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
    ("NUMERO", r"[0-9]+"),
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


def posicion(codigo, indice):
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

        linea, columna = posicion(codigo, coincidencia.start())
        dato = (linea, columna, tipo, lexema)
        tokens.append(dato)

        if tipo == "ERROR_LEXICO":
            errores.append(dato)

    return tokens, errores


def mostrar(tokens, errores):
    print(f"{'LINEA':<8}{'COLUMNA':<10}{'TOKEN':<25}LEXEMA")
    print("-" * 55)
    for linea, columna, tipo, lexema in tokens:
        print(f"{linea:<8}{columna:<10}{tipo:<25}{lexema}")

    print()
    if errores:
        print(f"Se encontraron {len(errores)} error(es) lexico(s):")
        for linea, columna, _, lexema in errores:
            print(
                f"- Caracter no reconocido {lexema!r} "
                f"en linea {linea}, columna {columna}."
            )
    else:
        print("No se encontraron errores lexicos.")


def main():
    ruta = Path(__file__).with_name("programa.txt")

    try:
        codigo = ruta.read_text(encoding="utf-8")
    except FileNotFoundError:
        print(f"Error: no se encontro el archivo {ruta.name}.")
        return
    except OSError as error:
        print(f"No se pudo leer el archivo: {error}")
        return

    tokens, errores = analizar(codigo)
    mostrar(tokens, errores)


if __name__ == "__main__":
    main()