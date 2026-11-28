def _identity_values(dimension: int):
    value = []
    for i in range(dimension):
        value.append([0]*i)
        value[i].extend([1])
        value[i].extend([0]*(dimension-i-1))

    return value