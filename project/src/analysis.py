from pathlib import Path
import numpy as np
import matplotlib.pyplot as plt
from load_data import load_data

folder = Path(__file__).parent.parent
(folder / "results").mkdir(exist_ok=True)
(folder / "charts").mkdir(exist_ok=True)


def mean(values):
    return sum(values) / len(values)


def sales_by(rows, field):
    totals = {}
    for row in rows:
        key = row[field]
        totals[key] = totals.get(key, 0) + row["world_million"]
    return totals


launches, games = load_data(folder / "data/source.csv")
gta5 = launches["Grand Theft Auto V"]
gta6 = launches["Grand Theft Auto VI"]
leader = max(launches, key=launches.get)

text = f"""Строк в CSV: {len(games) + len(launches)}
Продажи на старте, млн долларов
GTA V за первые 24 часа: {gta5:.1f}
GTA VI за день релиза: {gta6:.1f}
Лидер: {leader}
Разница: {gta6 - gta5:.1f} млн долларов
Отношение GTA VI к GTA V: {gta6 / gta5:.2f}
"""

years = sales_by(games, "year")
platforms = sales_by(games, "platform")
best = max(platforms, key=platforms.get)
regional = [row["na_million"] + row["eu_million"] for row in games]

text += f"""
Архив Take-Two: {len(games)} версий игр, продажи в млн копий
Лидирующая платформа: {best} ({platforms[best]:.2f})
Средние продажи в Северной Америке и Европе вместе: {mean(regional):.2f}
Мировые продажи по году выхода версии (не по году покупки):
"""
for year in sorted(years):
    text += f"{year}: {years[year]:.2f}\n"

values = np.array([row["world_million"] for row in games])
table = np.array([[row["na_million"], row["eu_million"]] for row in games])
above_average = values[values > values.mean()]

text += f"""
NumPy. Мировые продажи одной версии, млн копий
Форма массива: {values.shape}
Среднее: {values.mean():.2f}
Максимум: {values.max():.2f}
Версий с продажами выше среднего: {len(above_average)}
Форма таблицы (Северная Америка, Европа): {table.shape}
Первые три строки:
{table[:3, :2]}
"""
print(text, end="")
(folder / "results/answers.txt").write_text(text, encoding="utf-8")


def save(fig, ax, name, title, x, y):
    ax.set(title=title, xlabel=x, ylabel=y)
    ax.set_axisbelow(True)
    ax.grid(axis="y", alpha=0.2)
    fig.savefig(folder / "charts" / name, dpi=160, bbox_inches="tight")
    plt.close(fig)


fig, ax = plt.subplots()
dates = sorted(years)
ax.plot(dates, [years[year] for year in dates], marker="o", color="teal")
ax.set_xticks(dates[::3])
save(fig, ax, "01_by_year.png", "Продажи игр Take-Two по году выхода версии",
     "Год выхода версии", "Продажи за всё время в архиве, млн копий")

fig, ax = plt.subplots()
bars = ax.bar(["GTA V (2013)\nПервые 24 часа", "GTA VI (2026)\nДень релиза"],
              [gta5, gta6], color=["teal", "#aa3668"], width=0.55)
ax.bar_label(bars, fmt="%.1f", padding=4)
ax.set_ylim(0, gta6 * 1.15)
save(fig, ax, "02_gta_launch.png", "GTA V и GTA VI на старте продаж",
     "Игра и период сравнения", "Розничные продажи, млн долларов США")
