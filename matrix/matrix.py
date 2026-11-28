class matrix:
    def __init__(self, values: list[list]):
        self.values = values
        self.ncols = len(values[0])
        self.nrows = len(values)

    def at(i, j):
        return self.values[i][j]

    def row(i):
        return self.values[i]

    def col(j):
        column = []

        for row in self.values:
            column.append(row[j])

        return column

    def __add__(self, otro):
        if isinstance(otro, matrix):
            C = matrix([[0] * self.ncols] * self.nrows)
            for row in range(self.nrows):
                for col in range(self.ncols):
                    C.values[row][col] = self.values[row][col] + otro.values[row][col]

            return C
        elif isinstance(otro, float) or isinstance(otro, int):
            C = matrix([[0] * self.ncols] * self.nrows)
            
            for row in range(self.nrows):
                for col in range(self.ncols):
                    C.values[row][col] = self.values[row][col] + otro
        else:
            raise ValueError(f"Error when adding a matrix with a {type(otro)}")

    def __radd__(self, otro):
        return self.__add__(otro)