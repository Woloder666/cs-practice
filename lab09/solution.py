import numpy as np


def make_hours() -> list[int]:
    hours = np.arange(0, 22, 3)
    return hours.tolist()


def vector_report(values: list[float]) -> dict:
    data = np.asarray(values, dtype=float)
    return {
        "third": float(data[2]),
        "last": float(data[-1]),
        "middle": data[2:6].tolist(),
        "every_second": data[::2].tolist(),
        "reversed": data[::-1].tolist(),
    }


def change_vector(values: list[float]) -> list[float]:
    data = np.asarray(values, dtype=float).copy()
    data[2:5] = 99
    data[::2] = -1
    return data.tolist()
