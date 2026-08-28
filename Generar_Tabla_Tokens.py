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
    ("ERROR_LEXICO", r".")
]


PATRON = re.compile(
    "|".join(
        f"(?P<{tipo}>{expresion})"
        for tipo, expresion in REGLAS
    )
)


def calcular_posicion(codigo, indice):
    linea = codigo.count("\n", 0, indice) + 1
    ultimo_salto = codigo.rfind("\n", 0, indice)
    columna = indice - ultimo_salto

    return linea, columna


def analizar(codigo):
    tabla_tokens = []

    for coincidencia in PATRON.finditer(codigo):
        token = coincidencia.lastgroup
        lexema = coincidencia.group()

        if token == "ESPACIO":
            continue

        if token == "IDENTIFICADOR" and lexema in PALABRAS_RESERVADAS:
            token = "PALABRA_RESERVADA"

        linea, columna = calcular_posicion(
            codigo,
            coincidencia.start()
        )

        tabla_tokens.append({
            "linea": linea,
            "columna": columna,
            "token": token,
            "lexema": lexema
        })

    return tabla_tokens


def mostrar_tabla(tabla):
    print(
        f"{'LÍNEA':<8}"
        f"{'COLUMNA':<10}"
        f"{'TOKEN':<25}"
        f"LEXEMA"
    )

    print("-" * 58)

    for elemento in tabla:
        print(
            f"{elemento['linea']:<8}"
            f"{elemento['columna']:<10}"
            f"{elemento['token']:<25}"
            f"{elemento['lexema']}"
        )


def main():
    archivo = Path(__file__).with_name("programa.txt")

    try:
        codigo = archivo.read_text(encoding="utf-8")
    except FileNotFoundError:
        print("Error: no se encontró programa.txt.")
        return
    except OSError as error:
        print(f"Error al leer el archivo: {error}")
        return

    tabla = analizar(codigo)

    mostrar_tabla(tabla)


if __name__ == "__main__":
    main()