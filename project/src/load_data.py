import csv


def load_data(path):
    with open(path, encoding="utf-8") as file:
        data = list(csv.DictReader(file))

    rows = []
    for row in data:
        if row["body_mass_g"] in ("", "NA") or row["flipper_length_mm"] in ("", "NA"):
            continue
        row["mass"] = float(row["body_mass_g"])
        row["flipper"] = float(row["flipper_length_mm"])
        rows.append(row)
    return len(data), rows
