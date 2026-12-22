from pathlib import Path
import numpy as np
import matplotlib.pyplot as plt
from load_data import load_data

folder = Path(__file__).parent.parent
(folder / "results").mkdir(exist_ok=True)
(folder / "charts").mkdir(exist_ok=True)


def mean(values):
    return sum(values) / len(values)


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

print(text, end="")
(folder / "results/answers.txt").write_text(text, encoding="utf-8")
