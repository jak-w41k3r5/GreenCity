import collection as c
import recycling as r
import analytics as a
import reports as rep

from storage import load_data

load_data()

while True:

    print("\n===== GREENCITY SYSTEM =====")

    print("1. Waste Collection")
    print("2. Recycling Management")
    print("3. Environmental Analytics")
    print("4. Reports")
    print("5. Exit")

    choice = input("Enter Choice: ")

    # PART A

    if choice == "1":

        print("\n1. Add Collection")
        print("2. Display Collections")
        print("3. Search Collection")
        print("4. Update Collection")
        print("5. Pending Collections")
        print("6. Waste Type Wise Collection")

        ch = input("Enter Choice: ")

        if ch == "1":
            c.add_collection()

        elif ch == "2":
            c.display_collection()

        elif ch == "3":
            c.search_collection()

        elif ch == "4":
            c.update_collection()

        elif ch == "5":
            c.pending_collection()

        elif ch == "6":
            c.waste_type_wise()

        else:
            print("Invalid Choice")

    # PART B

    elif choice == "2":

        print("\n1. Add Recycling Record")
        print("2. Classify Waste")
        print("3. Total Recycled Quantity")
        print("4. Update Recycling")
        print("5. Maximum Waste Area")
        print("6. Recycling Percentage")

        ch = input("Enter Choice: ")

        if ch == "1":
            r.add_recycling()

        elif ch == "2":
            r.classify_waste()

        elif ch == "3":
            print(r.total_recycled(), "kg")

        elif ch == "4":
            r.update_recycling()

        elif ch == "5":
            r.maximum_waste_area()

        elif ch == "6":
            print(round(r.recycling_percentage(), 2), "%")

        else:
            print("Invalid Choice")

    # PART C

    elif choice == "3":

        print("\n1. Top 3 Areas")
        print("2. Total Waste")
        print("3. Most Common Waste")
        print("4. Average Waste")
        print("5. Recycled vs Remaining")
        print("6. Low Recycling Areas")

        ch = input("Enter Choice: ")

        if ch == "1":
            a.top_3_areas()

        elif ch == "2":
            print(a.total_waste(), "kg")

        elif ch == "3":
            a.common_waste()

        elif ch == "4":
            print(round(a.average_waste(), 2), "kg")

        elif ch == "5":
            a.recycled_vs_remaining()

        elif ch == "6":
            a.low_recycling_areas()

        else:
            print("Invalid Choice")

    # PART D

    elif choice == "4":

        print("\n1. Area Wise Report")
        print("2. Environmental Report")
        print("3. Save All Data")

        ch = input("Enter Choice: ")

        if ch == "1":
            rep.area_report()

        elif ch == "2":
            rep.environmental_report()

        elif ch == "3":
            rep.save_all()

        else:
            print("Invalid Choice")

    elif choice == "5":

        rep.save_all()
        print("Exiting GreenCity...")
        break

    else:
        print("Invalid Choice")