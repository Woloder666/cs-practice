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


def cap_above(values: list[float], limit: float) -> list[float]:
    data = np.asarray(values, dtype=float).copy()
    data[data > limit] = limit
    return data.tolist()


def celsius_to_fahrenheit(values: list[float]) -> list[float]:
    data = np.asarray(values, dtype=float)
    fahrenheit = data * 9 / 5 + 32
    return fahrenheit.tolist()


if __name__ == "__main__":
    hours = make_hours()
    print(hours)
    print(vector_report(hours))
    print(change_vector(hours))
    print(cap_above([12, 27, 19, 30], 25))
    print(celsius_to_fahrenheit([0, 20, 100]))

    assert hours == [0, 3, 6, 9, 12, 15, 18, 21]
    assert cap_above([], 25) == []
    assert celsius_to_fahrenheit([]) == []
