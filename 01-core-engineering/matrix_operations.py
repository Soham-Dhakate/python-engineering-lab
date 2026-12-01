def print_matrix(title: str, matrix: list[list[int]]):
    print(f"\n{title}:")
    for row in matrix:
        print("  ", row)


def add_matrices(a: list[list[int]], b: list[list[int]]) -> list[list[int]]:
    return [[a[i][j] + b[i][j] for j in range(len(a[0]))] for i in range(len(a))]


def transpose_matrix(a: list[list[int]]) -> list[list[int]]:
    return [[a[j][i] for j in range(len(a))] for i in range(len(a[0]))]


def multiply_matrices(a: list[list[int]], b: list[list[int]]) -> list[list[int]]:
    result = [[0] * len(b[0]) for _ in range(len(a))]
    for i in range(len(a)):
        for j in range(len(b[0])):
            for k in range(len(b)):
                result[i][j] += a[i][k] * b[k][j]
    return result


if __name__ == "__main__":
    mat_a = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
    mat_b = [[9, 8, 7], [6, 5, 4], [3, 2, 1]]

    print_matrix("Matrix A", mat_a)
    print_matrix("Matrix B", mat_b)
    print_matrix("A + B", add_matrices(mat_a, mat_b))
    print_matrix("Transpose of A", transpose_matrix(mat_a))
    print_matrix("A x B", multiply_matrices(mat_a, mat_b))
