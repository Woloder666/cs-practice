from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np


def draw_library(ax, days, visitors):
    ax.plot(days, visitors, marker="o")
    ax.set_title("Посещения библиотеки за неделю")
    ax.set_xlabel("День недели")
    ax.set_ylabel("Посетители, чел.")
    ax.grid()


def draw_courses(ax, courses, students):
    bars = ax.bar(courses, students)
    ax.bar_label(bars, padding=3)
    ax.set_title("Запись на факультативы")
    ax.set_xlabel("Факультатив")
    ax.set_ylabel("Студенты, чел.")
    ax.set_ylim(0, 40)


def main():
    charts = Path(__file__).parent / "charts"
    charts.mkdir(exist_ok=True)

    days = ["Пн", "Вт", "Ср", "Чт", "Пт", "Сб", "Вс"]
    visitors = [42, 55, 61, 58, 76, 33, 18]
    courses = ["Python", "Английский", "Дизайн", "Робототехника"]
    students = [34, 21, 17, 28]

    fig, ax = plt.subplots(layout="constrained")
    draw_library(ax, days, visitors)
    fig.savefig(charts / "01_library.png", dpi=150)
    plt.close(fig)

    fig, ax = plt.subplots(layout="constrained")
    draw_courses(ax, courses, students)
    fig.savefig(charts / "02_courses.png", dpi=150)
    plt.close(fig)

    travel_minutes = np.array([
        8, 10, 12, 12, 14, 15, 15, 16, 17, 18,
        18, 19, 20, 20, 21, 22, 23, 24, 25, 26,
        28, 30, 32, 35, 37, 40, 42, 45, 48, 52,
    ])
    fig, ax = plt.subplots(layout="constrained")
    ax.hist(travel_minutes, bins=6, edgecolor="white")
    ax.set_title("Время на дорогу до университета")
    ax.set_xlabel("Время, мин")
    ax.set_ylabel("Число студентов")
    ax.set_axisbelow(True)
    ax.grid(axis="y")
    fig.savefig(charts / "03_travel_time.png", dpi=150)
    plt.close(fig)

    study_hours = [1, 1.5, 2, 2.5, 3, 3.5, 4, 4.5, 5, 6]
    test_score = [42, 47, 51, 56, 58, 64, 67, 71, 74, 81]
    fig, ax = plt.subplots(layout="constrained")
    ax.scatter(study_hours, test_score, s=70, alpha=0.7)
    ax.set_title("Подготовка и результат теста")
    ax.set_xlabel("Подготовка, часы")
    ax.set_ylabel("Баллы")
    fig.savefig(charts / "04_study_score.png", dpi=150)
    plt.close(fig)

    fig, axes = plt.subplots(1, 2, figsize=(12, 4))
    draw_library(axes[0], days, visitors)
    draw_courses(axes[1], courses, students)
    fig.suptitle("Данные студенческого кампуса")
    fig.tight_layout()
    fig.savefig(charts / "05_two_panels.png", dpi=150)
    plt.close(fig)


if __name__ == "__main__":
    main()
