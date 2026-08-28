import re


CASOS = [
    "123abc",
    "@usuario",
    '"Hola',
    "12.5.8",
    "A === B",
    "#contador",
]

# Las reglas de errores formados por varios caracteres deben ubicarse primero.
REGLAS = [
    ("ERROR_DECIMAL_MAL_FORMADO", r"[0-9]+(?:\.[0-9]+){2,}"),
    ("ERROR_IDENTIFICADOR_MAL_FORMADO", r"[0-9]+[A-Za-z_][A-Za-z0-9_]*"),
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


def mostrar_caso(entrada):
    tokens, errores = analizar(entrada)

    print(f"Entrada: {entrada}")
    if errores:
        for error in errores:
            descripcion = error["tipo"].removeprefix("ERROR_").replace("_", " ")
            print("Tipo de error: ERROR LEXICO - " + descripcion)
            print("Lexema/caracter problematico: " + repr(error["lexema"]))
            print(f"Linea: {error['linea']}")
            print(f"Columna: {error['columna']}")
            print("Accion: informar el error y continuar el analisis")
    else:
        print("Tipo de error: ninguno desde el punto de vista lexico")

    if tokens:
        print("Tokens reconocidos:")
        for token in tokens:
            print(
                f"  {token['tipo']:<24} {token['lexema']!r} "
                f"(linea {token['linea']}, columna {token['columna']})"
            )
    print("-" * 65)


for caso in CASOS:
    mostrar_caso(caso)