# Масса пингвинов архипелага Палмера

Автор проекта — Илья Константиновский.

**Исследовательский вопрос:** как различается средняя масса пингвинов по видам и годам и как масса связана с длиной ласта?

Использован оригинальный [CSV Palmer Penguins](https://github.com/allisonhorst/palmerpenguins/blob/main/inst/extdata/penguins.csv), который подготовили Allison Horst, Alison Hill и Kristen Gorman. Данные доступны по [CC0](https://allisonhorst.github.io/palmerpenguins/). В файле 344 наблюдения за 2007–2009 годы. Python исключает две строки без массы и длины ласта. При анализе остаётся 342 наблюдения.

## Запуск

Из корня репозитория в терминале:

```sh
python3 -m pip install numpy matplotlib
python3 project/src/analysis.py
```

Скрипт читает `data/source.csv`, печатает результаты и записывает их в [results/answers.txt](results/answers.txt). Четыре графика сохраняются в [charts](charts). Пять выводов и ограничение данных приведены в [report.md](report.md).

Для защиты можно показать выражение `values[values > values.mean()]`. Сначала сравнение с общей средней создаёт маску из `True` и `False`, затем NumPy оставляет массы, которым соответствует `True`. Таких наблюдений 149.

## Дашборд DataLens

Дашборд пока не опубликован. После публикации сохраните его публичный URL строкой в `dashboard/LINK.txt`, а скриншот — в `dashboard/dashboard.png`.

1. Создайте подключение **Файлы**, загрузите тот же `data/source.csv` и создайте датасет. Оставьте `body_mass_g` и `flipper_length_mm` строками на этапе загрузки, чтобы сохранить исходные `NA`. Год можно хранить целым числом. [Загрузка CSV](https://yandex.cloud/ru/docs/datalens/operations/connection/create-file)
2. Добавьте два вычисляемых поля. **Масса, кг**: `IF [body_mass_g] = 'NA' THEN NULL ELSE FLOAT([body_mass_g]) / 1000 END`. **Масса на мм ласта**: `IF [body_mass_g] = 'NA' OR [flipper_length_mm] = 'NA' THEN NULL ELSE FLOAT([body_mass_g]) / FLOAT([flipper_length_mm]) END`. Для средних выбирайте агрегацию **Среднее**. [Вычисляемые поля](https://yandex.cloud/ru/docs/datalens/concepts/calculations/formula-syntax)
3. Соберите четыре чарта из этого датасета:

   | Чарт | Поля |
   | --- | --- |
   | Столбцы | Вид (`species`), средняя масса в кг, нижняя граница оси Y — 0 |
   | Линия | Год (`year`), средняя масса в кг, сортировка по году |
   | Круговая диаграмма | Вид (`species`), число наблюдений с массой: `COUNT([Масса, кг])` |
   | Таблица | Вид, число наблюдений с массой, средняя масса в кг, средняя масса на мм ласта |

4. Добавьте на дашборд два селектора из того же датасета — `species` и `island`. Проверьте, что оба меняют данные во всех четырёх чартах. [Селекторы](https://yandex.cloud/ru/docs/datalens/dashboard/selector)
5. В меню дашборда выберите «Поделиться» → «Публично», включите публичный доступ и скопируйте ссылку. Проверьте её в приватном окне браузера, затем сохраните ссылку и скриншот в `dashboard`. [Публикация](https://yandex.cloud/ru/docs/datalens/concepts/datalens-public)
