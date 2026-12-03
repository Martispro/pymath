def _substitute(expresion: list, values: dict) -> list:
    resul = []

    for i in expresion:
        if i in values.keys():
            resul.append(str(values[i]))
        else:
            resul.append(i)

    return resul