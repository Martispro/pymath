from ._utilities import _identity_values

class matrix:
    def __init__(self, values: list[list]):
        self.values = values
        self.ncols = len(values[0])
        self.nrows = len(values)

    def at(i, j = None):
        if j is None:
            return self.values[i]
        return self.values[i][j]

    def __getitem__(self, index):
        return self.values[index]

    def __setitem__(self, index, value):
        self.values[index] = value

    def __delitem__(self, index):
        self.values[index] = [0]*self.ncols

    def row(i):
        return self.values[i]

    def col(j):
        column = []

        for row in self.values:
            column.append(row[j])

        return column

    def rows(self):
        return self.values

    def cols(self):
        columns = []
        column = []

        for i in range(self.nrows):
            for j in range(self.ncols):
                column.append(self.values[j][i])
            columns.append(column)
            column = []
        
        return columns

    def __add__(self, otro):
        from .vector import vector
        if isinstance(otro, matrix):
            if sefl.nrows != otro.nrows and self.ncols != otro.ncols:
                raise ValueError("Both matrix must be same dimension.")
            
            C = matrix([[0] * self.ncols for _ in range(self.nrows)])
            for row in range(self.nrows):
                for col in range(self.ncols):
                    C.values[row][col] = self.values[row][col] + otro.values[row][col]

            return C

        elif isinstance(otro, vector):
            if otro.dimension != self.ncols:
                raise ValueError("Matrix must be same dimension as the vector")
            elif self.nrows != 1:
                raise ValueError("Matrix must be only one row")

            C = matrix([0]*otro.dimension)

            for i in range(otro.dimension):
                C.values[0][i] = self.values[0][i] + otro.values[i]

            return C

        elif isinstance(otro, float) or isinstance(otro, int):
            C = matrix([[0] * self.ncols for _ in range(self.nrows)])
            
            for row in range(self.nrows):
                for col in range(self.ncols):
                    C.values[row][col] = self.values[row][col] + otro

            return C
        else:
            return NotImplemented

    def __radd__(self, otro):
        from .vector import vector
        if isinstance(otro, matrix) or isinstance(otro, float) or isinstance(otro, int):
            return self.__add__(otro)
        elif isinstance(otro, vector):
            return otro.__add__(self)
        else:
            return NotImplemented

    def __sub__(self, otro):
        from .vector import vector
        if isinstance(otro, matrix):
            if sefl.nrows != otro.nrows and self.ncols != otro.ncols:
                raise ValueError("Both matrix must be same dimension.")
            
            C = matrix([[0] * self.ncols for _ in range(self.nrows)])
            for row in range(self.nrows):
                for col in range(self.ncols):
                    C.values[row][col] = self.values[row][col] - otro.values[row][col]

            return C
        elif isinstance(otro, float) or isinstance(otro, int):
            C = matrix([[0] * self.ncols for _ in range(self.nrows)])
            
            for row in range(self.nrows):
                for col in range(self.ncols):
                    C.values[row][col] = self.values[row][col] - otro

            return C
        elif isinstance(otro, vector):
            if otro.dimension != self.ncols:
                raise ValueError("Matrix must be same dimension as the vector")
            elif self.nrows != 1:
                raise ValueError("Matrix must be only one row")

            C = matrix([0]*otro.dimension)

            for i in range(otro.dimension):
                C.values[0][i] = self.values[0][i] - otro.values[i]

            return C
        else:
            return NotImplemented

    def __rsub__(self, otro):
        from .vector import vector
        if isinstance(otro, matrix) or isinstance(otro, float) or isinstance(otro, int):
            return self.__sub__(otro)
        elif isinstance(otro, vector):
            return otro.__sub__(self)
        else:
            return NotImplemented

    def __mul__(self, otro):
        from .vector import vector
        if isinstance(otro, int) or isinstance(otro, float):
            C = matrix([[0] * self.ncols for _ in range(self.nrows)])

            for i in range(self.nrows):
                for j in range(self.ncols):
                    C.values[i][j] = self.values[i][j] * otro

            return C
        
        elif isinstance(otro, matrix):
            if self.ncols != otro.nrows:
                raise ValueError(f"Cannot multiply a {self.nrows}x{self.ncols} matrix with a {otro.nrows}x{otro.ncols} matrix")
            
            C = matrix([[0] * otro.ncols for _ in range(self.nrows)])
            for i in range(self.nrows):
                for j in range(otro.ncols):
                    for index in range(self.ncols):
                        C.values[i][j] += self.values[i][index] * otro.values[index][j]

            return C

        elif isinstance(otro, vector):
            if self.ncols != otro.dimension:
                raise ValueError("Incompatible dimensions between the matrix and the vector")
            
            C = matrix([0]*self.ncols)

            for i in range(self.ncols):
                for index in range(self.ncols):
                    C.values[0][i] += self.values[i][index] * otro.value[index]

            return C

        else:
            return NotImplemented

    def __rmul__(self, otro):
        from .vector import vector
        if isinstance(otro, int) or isinstance(otro, float):
            return self.__mul__(otro)
        
        elif isinstance(otro, matrix):
            return otro.__mul__(self)

        elif isinstance(otro, vector):
            return otro.__mul__(self)

        else:
            return NotImplemented

    def __neg__(self):
        return self.__mul__(-1)

    def transpose(self):
        C = matrix([[0] * self.ncols for _ in range(self.nrows)])

        for i in range(self.nrows):
            for j in range(self.ncols):
                C.values[i][j] = self.values[j][i]

        return C

    def inverse(self):
        C = matrix([[0] * self.ncols for _ in range(self.nrows)])

        pass

    def __invert__(self):
        return self.inverse()

    def __str__(self):
        return "\n".join(map(str, self.values))

    def __repr__(self):
        return f"Matrix({self.values})"

class zero_matrix(matrix):
    def __init__(self, rows, columns):
        self.nrows = rows
        self.ncols = columns
        self.values = [[0]*columns for _ in range(rows)]

    def inverse(self):
        raise ValueError("Zero matrix cannot be inverted")

class identity(matrix):
    def __init__(self, dimension):
        self.nrows = dimension
        self.ncols = dimension
        self.dimension = dimension
        self.values = _identity_values(dimension)

    def inverse(self):
        return self