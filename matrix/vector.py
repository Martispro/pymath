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
                raise ValueError("Bpth vectors must be same dimension.")
            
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