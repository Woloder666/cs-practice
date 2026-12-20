from pathlib import Path

from load_data import load_data


PROJECT = Path(__file__).resolve().parents[1]


def mean(values):
    return sum(values) / len(values)


def main():
    total, rows = load_data(PROJECT / "data" / "source.csv")
    average = mean([row["mass"] for row in rows])
    lines = [
        f"Прочитано строк: {total}",
        f"Использовано строк: {len(rows)}",
        f"Строк с пропусками: {total - len(rows)}",
        f"Средняя масса: {average:.2f} г",
    ]
    text = "\n".join(lines) + "\n"
    print(text, end="")
    results = PROJECT / "results"
    results.mkdir(exist_ok=True)
    (results / "answers.txt").write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
