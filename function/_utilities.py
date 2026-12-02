def _substitute(expresion:str, values: dict):
    resul = ""

    for i in expresion:
        if i in values.keys():
            resul += str(values[i])
        else:
            resul += i

    return resul