import csv


def load_data(path):
    launches = {}
    games = []
    with open(path, encoding="utf-8") as file:
        for row in csv.DictReader(file):
            if row["day1_usd_million"]:
                launches[row["game"]] = float(row["day1_usd_million"])
            else:
                row["year"] = int(row["year"])
                row["world_million"] = float(row["world_million"])
                row["na_million"] = float(row["na_million"])
                row["eu_million"] = float(row["eu_million"])
                games.append(row)
    return launches, games
