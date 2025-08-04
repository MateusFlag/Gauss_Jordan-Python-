class GaussJordan:
    def __init__(self, matrix):
        self.matrix = matrix
    
    def print_matrix(self, decimals=3):
        for row in self.matrix:
            print([round(x, decimals) + 0 for x in row])
    
    def zeros_matrix(self, rows, cols):
        return [[0.0 for _ in range(cols)] for _ in range(rows)]
    
    def coef_matrix(self):
        rows = len(self.matrix)
        cols = len(self.matrix[0])
        MC = self.zeros_matrix(rows, cols - 1)
        for i in range(rows):
            for j in range(cols - 1):
                MC[i][j] = self.matrix[i][j]
        return MC
    
    def determinant(self, AM):
        n = len(AM)
        for fd in range(n):
            if AM[fd][fd] == 0:
                for j in range(fd + 1, n):
                    if AM[j][fd] != 0:
                        AM[fd], AM[j] = AM[j], AM[fd]
                        break
                else:
                    raise ValueError("Matriz singular!")
            for i in range(fd + 1, n):
                crScaler = AM[i][fd] / AM[fd][fd]
                for j in range(n):
                    AM[i][j] -= crScaler * AM[fd][j]
        product = 1.0
        for i in range(n):
            product *= AM[i][i]
        return product
    
    def verifica_non_singularidade(self):
        det = self.determinant(self.coef_matrix())
        if det != 0:
            return True
        else:
            raise ArithmeticError("Matriz Singular!")
    
    def GaussJordanMethod(self):
        print("Matriz original:")
        self.print_matrix()
        
        coef_matrix = self.coef_matrix()
        print("Matriz de coeficientes:")
        self.print_matrix()
        
        self.verifica_non_singularidade()
        
        det = self.determinant(coef_matrix)
        print(f"Determinante: {det}")
        
        temp_matrix = self.zeros_matrix(len(self.matrix), len(self.matrix[0]))
        for i in range(len(self.matrix)):
            for j in range(len(self.matrix[0])):
                temp_matrix[i][j] = self.matrix[i][j]

        n = len(self.matrix)
        m = len(self.matrix[0])
        
        for i in range(n):
            
            if self.matrix[i][i] == 0:
                for j in range(i + 1, n):
                    self.matrix[i], self.matrix[j] = self.matrix[j], self.matrix[i]
                    break
                else:
                    raise ValueError("Matriz singular!")
            
            divisor = self.matrix[i][i]
            for k in range(m):
                self.matrix[i][k] /= divisor
            
            
            for j in range(n):
                if i != j:
                    coef = self.matrix[j][i]
                    for k in range(m):
                        self.matrix[j][k] -= coef * self.matrix[i][k]
        
        print("Matriz calculada de Gauss-Jordan:")
        self.print_matrix()


# Exemplos
#matrix = [[3.0, 2.0, -4.0, 3.0], [2.0, 3.0, 3.0, 15.0], [5.0, -3, 1.0, 14.0]]
#matrix = [[0, 2, 0, 1, 0], [2, 2, 3, 2, -2], [4, -3, 0, 1, -7], [6, 1, -6, -5, 6]]

# Questoes da lista 2

#matrix = [[2, 3, 5], [4, -1, 7]]

#matrix = [[2, 3, 1, 0], [1, -2, -1, 1], [1, 4, 1, 2]]

#matrix = [[2, 2, -3, 4], [1, 3, 1, 11], [2, 5, -4, 13]]

#matrix = [[1, 1, 1, 1], [1, -1, 1, 2], [2, 2, 2, 5]]

#matrix = [[1, 1, 1, 1], [1, -1, 1, 2], [2, 0, 2, 3]]

matrix = [[2, 1, -2, 10], [3, 2, 2, 1], [5, 4, 3, 4]]
calculo = GaussJordan(matrix)
calculo.GaussJordanMethod()
