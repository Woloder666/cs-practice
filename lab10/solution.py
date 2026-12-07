import numpy as np


def make_table(rows: int, columns: int) -> list[list[int]]:
    numbers = np.arange(rows * columns)
    return numbers.reshape(rows, columns).tolist()


def rectangle(
    matrix: list[list[float]],
    row_start: int,
    row_stop: int,
    column_start: int,
    column_stop: int,
) -> list[list[float]]:
    array = np.array(matrix)
    return array[row_start:row_stop, column_start:column_stop].tolist()


def replace_rectangle(
    matrix: list[list[float]],
    row_start: int,
    row_stop: int,
    column_start: int,
    column_stop: int,
    value: float,
) -> list[list[float]]:
    result = np.asarray(matrix, dtype=float).copy()
    result[row_start:row_stop, column_start:column_stop] = value
    return result.tolist()


def matrix_vector_product(
    matrix: list[list[float]], vector: list[float]
) -> list[float]:
    result = np.array(matrix) @ np.array(vector)
    return result.tolist()
