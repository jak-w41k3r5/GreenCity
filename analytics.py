from storage import *
from recycling import total_recycled

def total_waste():

    total = 0

    for record in collections:

        if record["Status"] == "Collected":
            total += record["Quantity"]

    return total

def area_wise_waste():

    areas = {}

    for record in collections:

        if record["Status"] == "Collected":

            area = record["Area"]

            if area not in areas:
                areas[area] = 0

            areas[area] += record["Quantity"]

    return areas

def top_3_areas():

    areas = area_wise_waste()

    top = sorted(areas, key=areas.get, reverse=True)

    print("Top 3 Waste Generating Areas:")

    for area in top[:3]:

        print(area, ":", areas[area], "kg")

def common_waste():

    types = {}

    for record in collections:

        if record["Status"] == "Collected":

            type = record["Type"]

            if type not in types:
                types[type] = 0

            types[type] += 1

    if len(types) == 0:
        print("No Records")
        return

    common = max(types, key=types.get)

    print("Most Common Waste Type:", common)

def average_waste():

    areas = area_wise_waste()

    if len(areas) == 0:
        return 0

    return total_waste() / len(areas)

def recycled_vs_remaining():

    total = total_waste()
    recycled = total_recycled()

    remaining = total - recycled

    print("Total Waste:", total, "kg")
    print("Recycled Waste:", recycled, "kg")
    print("Not Yet Recycled:", remaining, "kg")

def low_recycling_areas():

    areas = area_wise_waste()

    print("Areas with Recycling Rate Below 50%:")

    for area in areas:

        recycled = 0

        for record in recycling:

            if record["Area"] == area:
                recycled += record["Recycled"]

        percentage = (recycled / areas[area]) * 100

        if percentage < 50:

            print(area, ":", round(percentage, 2), "%")