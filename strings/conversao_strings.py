def camel_case(texto):
    resultado = ""
    maiuscula = False

    for letra in texto:
        if letra == " ":
            maiuscula = True

        elif letra != " ":
            if maiuscula == True:
                resultado = resultado + letra.upper()
                maiuscula = False
            else:
                resultado = resultado + letra

    return resultado

def pascal_case(texto):
    resultado = ""
    maiuscula = True

    for letra in texto:
        if letra == " ":
            maiuscula = True

        elif letra != " ":
            if maiuscula == True:
                resultado = resultado + letra.upper()
                maiuscula = False
            else:
                resultado = resultado + letra

    return resultado

def snake_case(texto):
    resultado = ""

    for letra in texto:
        if letra == " ":
            resultado = resultado + "_"

        else:
            resultado = resultado + letra

    return resultado

def screaming_snake_case(texto):
    resultado = ""

    for letra in texto:
        if letra == " ":
            resultado = resultado + "_"

        else:
            resultado = resultado + letra.upper()

    return resultado

def kebab_case(texto):
    resultado = ""

    for letra in texto:
        if letra == " ":
            resultado = resultado + "-"

        else:
            resultado = resultado + letra

    return resultado

def screaming_kebab_case(texto):
    resultado = ""

    for letra in texto:
        if letra == " ":
            resultado = resultado + "-"

        else:
            resultado = resultado + letra.upper()

    return resultado