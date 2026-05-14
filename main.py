class Matrix:
    def __init__(self, matrix):
        self.matrix = matrix
        self.rows = len(matrix)
        self.cols = len(matrix[0])

    def is_square(self):
        return self.rows == self.cols

    def determinant(self):
        if not self.is_square():
            raise ValueError("Matrix is not square")
        if self.rows == 1:
            return self.matrix[0][0]
        if self.rows == 2:
            return self.matrix[0][0]*self.matrix[1][1] - self.matrix[0][1]*self.matrix[1][0]
        det = 0
        for c in range(self.cols):
            det += ((-1)**c)*self.matrix[0][c]*self.cofactor(0, c)
        return det

    def minor(self, row, col):
        return [row[:col] + row[col+1:] for row in (self.matrix[:row]+self.matrix[row+1:])]

    def cofactor(self, row, col):
        return Matrix(self.minor(row, col)).determinant()

    def __str__(self):
        return '\n'.join([' '.join([str(num) for num in row]) for row in self.matrix])

def main():
    matrix = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
    m = Matrix(matrix)
    print(m)
    print("Determinant: ", m.determinant())

    matrix2 = [[1, 2], [3, 4]]
    m2 = Matrix(matrix2)
    print(m2)
    print("Determinant: ", m2.determinant())

    matrix3 = [[1]]
    m3 = Matrix(matrix3)
    print(m3)
    print("Determinant: ", m3.determinant())

    try:
        matrix4 = [[1, 2, 3], [4, 5, 6]]
        m4 = Matrix(matrix4)
        print(m4)
        print("Determinant: ", m4.determinant())
    except ValueError as e:
        print(e)

if __name__ == "__main__":
    main()