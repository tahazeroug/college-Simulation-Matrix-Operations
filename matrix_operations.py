# matrix_operations.py

def validate_addition(A, B):
    return len(A) == len(B) and len(A[0]) == len(B[0])


def validate_multiplication(A, B):
    return len(A[0]) == len(B)


def add_matrices(A, B, mode="normal"):
    if not validate_addition(A, B):
        raise ValueError("Matrices must have same dimensions.")

    rows = len(A)
    cols = len(A[0])
    result = [[0 for _ in range(cols)] for _ in range(rows)]

    for i in range(rows):
        for j in range(cols):
            if mode == "normal":
                result[i][j] = A[i][j] + B[i][j]
            elif mode == "absolute":
                result[i][j] = abs(A[i][j] + B[i][j])
            elif mode == "weighted":
                result[i][j] = 0.5 * A[i][j] + 0.5 * B[i][j]
            else:
                raise ValueError("Invalid addition mode.")

    return result


def multiply_matrices(A, B):
    if not validate_multiplication(A, B):
        raise ValueError("Invalid dimensions for multiplication.")

    rows_A = len(A)
    cols_A = len(A[0])
    cols_B = len(B[0])

    result = [[0 for _ in range(cols_B)] for _ in range(rows_A)]

    for i in range(rows_A):
        for j in range(cols_B):
            for k in range(cols_A):
                result[i][j] += A[i][k] * B[k][j]

    return result
