from pathlib import Path

import numpy as np

from load_data import load_data
from plot_data import draw_charts


PROJECT = Path(__file__).resolve().parents[1]


def mean(values):
    return sum(values) / len(values)


def mean_mass_by(rows, field):
    groups = {}
    for row in rows:
        key = row[field]
        if key not in groups:
            groups[key] = []
        groups[key].append(row["mass"])
    return {key: mean(groups[key]) for key in sorted(groups)}


def numpy_report(rows):
    values = np.array([row["mass"] for row in rows])
    table = np.array([[row["mass"], row["flipper"]] for row in rows])
    above_average = values[values > values.mean()]
    return [
        "",
        "NumPy:",
        f"Форма массива массы: {values.shape}",
        f"Среднее и максимум массы: {values.mean():.2f} и {values.max():.2f} г",
        f"Наблюдений с массой выше среднего: {len(above_average)}",
        f"Форма таблицы (масса, длина ласта): {table.shape}",
        f"Первые три строки и два столбца:\n{table[:3, :2]}",
    ]


def main():
    total, rows = load_data(PROJECT / "data" / "source.csv")
    average = mean([row["mass"] for row in rows])
    lines = [
        f"Прочитано строк: {total}",
        f"Использовано строк: {len(rows)}",
        f"Строк с пропусками: {total - len(rows)}",
        f"Средняя масса: {average:.2f} г",
    ]
    species = mean_mass_by(rows, "species")
    leader = max(species, key=species.get)
    lines.append(f"Вид с максимальной средней массой: {leader} ({species[leader]:.2f} г)")
    lines.append("Средняя масса по видам, г:")
    for name, mass in species.items():
        lines.append(f"  {name}: {mass:.2f}")
    years = mean_mass_by(rows, "year")
    lines.append("Средняя масса по годам, г:")
    for year, mass in years.items():
        lines.append(f"  {year}: {mass:.2f}")
    difference = species["Gentoo"] - species["Adelie"]
    lines.append(f"Разница средних Gentoo и Adelie: {difference:.2f} г")
    mass_per_mm = [row["mass"] / row["flipper"] for row in rows]
    lines.append(f"Среднее отношение массы к длине ласта: {mean(mass_per_mm):.2f} г/мм")
    lines.extend(numpy_report(rows))
    text = "\n".join(lines) + "\n"
    print(text, end="")
    results = PROJECT / "results"
    results.mkdir(exist_ok=True)
    (results / "answers.txt").write_text(text, encoding="utf-8")
    draw_charts(rows, years, species, PROJECT / "charts")


if __name__ == "__main__":
    main()
