class vector:
    def __init__(self, values: list):
        self.values = values
        self.dimension = len(values)

    def at(self, index):
        return self.values[index]

    def __getitem__(self, index):
        return self.values[index]

    def __setitem__(self, index, value):
        self.values[index] = value

    def __delitem__(self, index):
        self.values[index] = 0

    def __add__(self, otro):
        from .matrix import matrix

        if isinstance(otro, vector):
            if self.dimension != otro.dimension:
                raise ValueError("Both vectors must be same dimension.")
            
            C = vector([0]*self.dimension)
            for i in range(self.dimension):
                C.values[i] = self.values[i] + otro.values[i]

            return C

        elif isinstance(otro, matrix):
            if self.dimension != otro.ncols:
                raise ValueError("Matrix must be same dimension as the vector")
            elif otro.nrows != 1:
                raise ValueError("Matrix must be only one row")

            C = vector([0]*self.dimension)
            for i in range(self.dimension):
                C.values[i] = self.values[i] + otro.values[0][i]

            return C

        else:
            return NotImplemented

    def __radd__(self, otro):
        from .matrix import matrix
        if isinstance(otro, vector):
            return self.__add__(otro)
        elif isinstance(otro, matrix):
            return otro.__add__(self)
        else:
            return NotImplemented

    def __sub__(self, otro):
        from .matrix import matrix
        if isinstance(otro, vector):
            if self.dimension != otro.dimension:
                raise ValueError("Bpth vectors must be same dimension.")
            
            C = vector([0]*self.dimension)
            for i in range(self.dimension):
                C.values[i] = self.values[i] - otro.values[i]

            return C
        elif isinstance(otro, matrix):
            if self.dimension != otro.ncols:
                raise ValueError("Matrix must be same dimension as the vector")
            elif otro.nrows != 1:
                raise ValueError("Matrix must be only one row")

            C = vector([0]*self.dimension)
            for i in range(self.dimension):
                C.values[i] = self.values[i] - otro.values[0][i]

            return C
        else:
            return NotImplemented

    def __rsub__(self, otro):
        from .matrix import matrix
        if isinstance(otro, vector):
            return self.__sub__(otro)
        elif isinstance(otro, matrix):
            return otro.__sub__(self)
        else:
            return NotImplemented

    def __mul__(self, otro):
        from .matrix import matrix
        if isinstance(otro, vector):
            if self.dimension != otro.dimension:
                raise ValueError("Both vectors must be same dimension")
            
            resul = 0
            for i in range(self.dimension):
                resul += self.values[i] * otro.values[i]

            return resul
        
        elif isinstance(otro, matrix):
            if self.dimension != otro.nrows:
                raise ValueError("the matrix should have same numer of rows as the dimension of the vector")

            C = vector([0]*self.dimension)
            for i in range(self.dimension):
                for index in range(self.dimension):
                    C.values[i] += self.values[index] * otro.values[index][i]

            return C

        elif isinstance(otro, int) or isinstance(otro, float):
            C = vector([0]*self.dimension)

            for i in range(self.dimension):
                C.values[i] = self.values[i] * otro

        else:
            return NotImplemented

    def __rmul__(self, otro):
        from .matrix import matrix
        if isinstance(otro, int) or isinstance(otro, float):
            return self.__mul__(otro)
        
        elif isinstance(otro, vector):
            return self.__mul__(otro)

        elif isinstance(otro, matrix):
            return otro.__mul__(self)

        else:
            return NotImplemented

    def __neg__(self):
        return self.__mul__(-1)

    def __str__(self):
        return f"({", ".join(map(str, self.values))})"

    def __repr__(self):
        return f"Vector({self.values})"

class zero_vector(vector):
    def __init__(self, dimension):
        self.dimension = dimension
        self.values = [0]*dimension