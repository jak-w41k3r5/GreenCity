import csv
import json

collections = []
recycling = []

waste_types = ["Plastic", "Paper", "Metal", "Glass", "Organic"]

def save_collections():
    with open("collections.csv", "w", newline="") as file:
        fields = ["ID", "Area", "Type", "Quantity", "Date", "Status"]

        writer = csv.DictWriter(file, fieldnames=fields)
        writer.writeheader()
        writer.writerows(collections)

def save_recycling():
    with open("recycling.json", "w") as file:
        json.dump(recycling, file, indent=4)

def load_data():
    try:
        with open("collections.csv", "r") as file:
            reader = csv.DictReader(file)

            for row in reader:
                row["Quantity"] = float(row["Quantity"])
                collections.append(row)

    except FileNotFoundError:
        pass

    try:
        with open("recycling.json", "r") as file:
            recycling.extend(json.load(file))

    except FileNotFoundError:
        pass