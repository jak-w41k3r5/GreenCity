from storage import *
from analytics import *
from recycling import *

def area_report():

    areas = area_wise_waste()

    for area in areas:

        print("\nArea:", area)
        print("Total Waste:", areas[area], "kg")

        recycled = 0

        for record in recycling:

            if record["Area"] == area:
                recycled += record["Recycled"]

        percentage = (recycled / areas[area]) * 100

        print("Recycled Waste:", recycled, "kg")

        print("Recycling Rate:",
              round(percentage, 2), "%")

def environmental_report():

    print("\n===== ENVIRONMENTAL REPORT =====")

    print("Total Waste:", total_waste(), "kg")

    print("Total Recycled:", total_recycled(), "kg")

    print("Recycling Percentage:",
          round(recycling_percentage(), 2), "%")

    print("Average Waste per Area:",
          round(average_waste(), 2), "kg")

    print()

    top_3_areas()

    print()

    common_waste()

    print()

    low_recycling_areas()

def save_all():

    save_collections()
    save_recycling()

    print("Data Saved Successfully!")