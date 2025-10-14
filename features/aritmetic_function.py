def aritmetic_function(cadena):
    nombre_funcion = cadena.split("(")[0].strip()
    params = cadena.split("(")[1].split(")")[0]

    valores = []

    for param in params.split(","):
        param = param.strip()
        if "=" in param:
            val = param.split("=")[1].strip()
        else:
            val = param
        if val:
            try:
                valores.append(int(val))
            except ValueError:
                return "Error: parámetro no numérico"

    if nombre_funcion == "suma":
        return sum(valores)
    elif nombre_funcion == "exponente":
        if len(valores) == 2:
            return valores[0] ** valores[1]
        else:
            return "Error: exponente requiere 2 valores"
    elif nombre_funcion == "division":
        if len(valores) != 2:
            return "Error: división requiere 2 valores"
        if valores[1] == 0:
            return "Error: división por cero"
        return valores[0] / valores[1]

    return "Ha ocurrido un error"
