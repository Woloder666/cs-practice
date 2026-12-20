import matplotlib.pyplot as plt


def save_chart(fig, ax, folder, name, title, xlabel, ylabel):
    ax.set_title(title)
    ax.set_xlabel(xlabel)
    ax.set_ylabel(ylabel)
    fig.savefig(folder / name, dpi=160, bbox_inches="tight")
    plt.close(fig)


def draw_charts(rows, years, species, folder):
    folder.mkdir(exist_ok=True)

    fig, ax = plt.subplots()
    ax.plot(list(years), list(years.values()), marker="o")
    ax.set_xticks(list(years))
    save_chart(fig, ax, folder, "01_by_year.png",
               "Средняя масса пингвинов по годам", "Год", "Средняя масса, г")

    fig, ax = plt.subplots()
    ax.bar(list(species), list(species.values()))
    ax.set_ylim(bottom=0)
    save_chart(fig, ax, folder, "02_by_species.png",
               "Средняя масса пингвинов по видам", "Вид", "Средняя масса, г")

    masses = [row["mass"] for row in rows]
    flippers = [row["flipper"] for row in rows]

    fig, ax = plt.subplots()
    ax.hist(masses, bins=10, edgecolor="white")
    save_chart(fig, ax, folder, "03_mass_histogram.png",
               "Распределение массы пингвинов", "Масса, г", "Число наблюдений")

    fig, ax = plt.subplots()
    ax.scatter(flippers, masses, alpha=0.55)
    save_chart(fig, ax, folder, "04_flipper_and_mass.png",
               "Длина ласта и масса пингвинов", "Длина ласта, мм", "Масса, г")
