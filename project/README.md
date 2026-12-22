# Продажи GTA VI в сравнении с GTA V

Автор — Илья Константиновский.

Я хотел узнать, во сколько раз продажи GTA VI в день выхода превысили продажи GTA V на старте и какую долю продаж игр Take-Two 2013 года дала GTA V.

## Откуда взял данные

В [source.csv](data/source.csv) я объединил 414 записей. Две из них нужны для сравнения старта игр в деньгах, остальные 412 — для анализа продаж в копиях.

Для GTA V я взял [данные Guinness за первые 24 часа](https://www.guinnessworldrecords.com/world-records/86759-highest-grossing-videogame-in-24-hours), для GTA VI — [оценку Take-Two за день релиза](https://www.take2games.com/ir/news/grand-theft-auto-vi-shatters-entertainment-box-office-records?pubDate=20261120). В столбце `day1_usd_million` суммы указаны в миллионах долларов без поправки на инфляцию. Пустые ячейки означают отсутствие данных.

Из [открытого CSV с продажами игр](https://github.com/CodingwithO/VideoGameSales/blob/master/vgsales.csv) я выбрал строки Take-Two Interactive с известным годом выхода. Одна строка — одна игра на одной платформе. Продажи указаны в миллионах копий на момент сбора данных. Год относится к выходу версии игры. GTA VI в этом архиве ещё нет.

## Что получилось

В [load_data.py](src/load_data.py) я разделил два вида данных. В [analysis.py](src/analysis.py) сравнил суммы на старте и получил разницу примерно в 4,65 раза. Затем посчитал, что на GTA V пришлось 72,1% продаж релизов Take-Two 2013 года в архиве.

С помощью NumPy я нашёл версии игр с продажами выше среднего. В Matplotlib построил [сравнение GTA V и GTA VI](charts/02_gta_launch.png) и ещё три [графика](charts) по архиву.

## Как запустить

В папке `cs-practice` выполните команды. Первая нужна только для установки библиотек.

```sh
python3 -m pip install numpy matplotlib
python3 project/src/analysis.py
```

Программа печатает результаты, обновляет [answers.txt](results/answers.txt) и сохраняет графики. Пять выводов и ограничения я записал в [report.md](report.md).

Дашборд Yandex DataLens пока не опубликован. Ссылка появится в [LINK.txt](dashboard/LINK.txt).
