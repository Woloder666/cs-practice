import csv


def load_data(path):
    rows = []
    total = 0
    with open(path, encoding="utf-8", newline="") as source:
        for row in csv.DictReader(source):
            total += 1
            if row["body_mass_g"] in ("", "NA") or row["flipper_length_mm"] in ("", "NA"):
                continue
            rows.append({
                "species": row["species"],
                "island": row["island"],
                "year": int(row["year"]),
                "mass": float(row["body_mass_g"]),
                "flipper": float(row["flipper_length_mm"]),
            })
    return total, rows
