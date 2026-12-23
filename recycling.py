from storage import *

def add_recycling():

    id = input("Enter Collection ID: ")

    for record in recycling:

        if record["ID"] == id:
            print("Recycling Record Already Exists")
            return

    for record in collections:

        if record["ID"] == id:

            if record["Status"] != "Collected":
                print("Waste Not Collected Yet")
                return

            quantity = float(input("Enter Recycled Quantity: "))

            if quantity < 0 or quantity > record["Quantity"]:
                print("Invalid Quantity")
                return

            data = {
                "ID": id,
                "Area": record["Area"],
                "Type": record["Type"],
                "Recycled": quantity
            }

            recycling.append(data)
            save_recycling()

            print("Recycling Record Added!")
            return

    print("Collection ID Not Found")

def classify_waste():

    print("Waste Categories:", waste_types)

    type = input("Enter Waste Type: ").title()

    if type in waste_types:
        print("Waste Category:", type)

    else:
        print("Invalid Waste Type")

def total_recycled():

    total = 0

    for record in recycling:
        total += record["Recycled"]

    return total

def update_recycling():

    id = input("Enter Record ID: ")

    for record in recycling:

        if record["ID"] == id:

            for c in collections:

                if c["ID"] == id:

                    quantity = float(
                        input("Enter New Recycled Quantity: ")
                    )

                    if 0 <= quantity <= c["Quantity"]:

                        record["Recycled"] = quantity

                        save_recycling()

                        print("Recycling Updated!")
                        return

                    else:
                        print("Invalid Quantity")
                        return

    print("Record Not Found")

def recycling_percentage():

    total = 0

    for record in collections:

        if record["Status"] == "Collected":
            total += record["Quantity"]

    if total == 0:
        return 0

    return (total_recycled() / total) * 100

def maximum_waste_area():

    areas = {}

    for record in collections:

        if record["Status"] == "Collected":

            area = record["Area"]

            if area not in areas:
                areas[area] = 0

            areas[area] += record["Quantity"]

    if len(areas) == 0:
        print("No Records")
        return

    maximum = max(areas, key=areas.get)

    print("Maximum Waste Area:", maximum)
    print("Quantity:", areas[maximum], "kg")