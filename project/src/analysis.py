from pathlib import Path
import numpy as np
import matplotlib.pyplot as plt
from load_data import load_data

folder = Path(__file__).parent.parent
(folder / "results").mkdir(exist_ok=True)
(folder / "charts").mkdir(exist_ok=True)


def mean(values):
    return sum(values) / len(values)


def mean_by(rows, field):
    groups = {}
    for row in rows:
        key = row[field]
        if key not in groups:
            groups[key] = []
        groups[key].append(row["mass"])
    return {key: mean(groups[key]) for key in sorted(groups)}


def group_text(groups):
    text = ""
    for name, mass in groups.items():
        text += f"  {name}: {mass:.2f}\n"
    return text.strip("\n")


def save(ax, name, title, x, y):
    ax.set(title=title, xlabel=x, ylabel=y)
    fig = ax.figure
    fig.savefig(folder / "charts" / name, dpi=160, bbox_inches="tight")
    plt.close(fig)


total, rows = load_data(folder / "data/source.csv")
species = mean_by(rows, "species")
years = mean_by(rows, "year")
leader = max(species, key=species.get)
difference = species["Gentoo"] - species["Adelie"]
ratios = [row["mass"] / row["flipper"] for row in rows]

table = np.array([[row["mass"], row["flipper"]] for row in rows])
values = table[:, 0]
above_average = values[values > values.mean()]

text = f"""Прочитано строк: {total}
Использовано строк: {len(rows)}
Строк с пропусками: {total - len(rows)}
Средняя масса: {mean(values):.2f} г
Вид с максимальной средней массой: {leader} ({species[leader]:.2f} г)
Средняя масса по видам, г:
{group_text(species)}
Средняя масса по годам, г:
{group_text(years)}
Разница средних Gentoo и Adelie: {difference:.2f} г
Среднее отношение массы к длине ласта: {mean(ratios):.2f} г/мм

NumPy:
Форма массива массы: {values.shape}
Среднее и максимум массы: {values.mean():.2f} и {values.max():.2f} г
Наблюдений с массой выше среднего: {len(above_average)}
Форма таблицы (масса, длина ласта): {table.shape}
Первые три строки и два столбца:
{table[:3, :2]}
"""
print(text, end="")
(folder / "results/answers.txt").write_text(text, encoding="utf-8")

fig, ax = plt.subplots()
ax.plot(list(years), list(years.values()), marker="o")
save(ax, "01_by_year.png", "Средняя масса пингвинов по годам", "Год", "Средняя масса, г")

fig, ax = plt.subplots()
ax.bar(list(species), list(species.values()))
ax.set_ylim(bottom=0)
save(ax, "02_by_species.png", "Средняя масса пингвинов по видам", "Вид", "Средняя масса, г")

fig, ax = plt.subplots()
ax.hist(values, bins=10, edgecolor="white")
save(ax, "03_mass_histogram.png", "Распределение массы пингвинов", "Масса, г", "Число наблюдений")

fig, ax = plt.subplots()
ax.scatter(table[:, 1], values, alpha=0.55)
save(ax, "04_flipper_and_mass.png", "Длина ласта и масса пингвинов", "Длина ласта, мм", "Масса, г")
