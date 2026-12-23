from storage import *

def add_collection():

    id = input("Enter Record ID: ")

    for record in collections:
        if record["ID"] == id:
            print("ID already exists!")
            return

    area = input("Enter Area Name: ").title()

    print("Waste Types:", waste_types)
    type = input("Enter Waste Type: ").title()

    if type not in waste_types:
        print("Invalid Waste Type")
        return

    quantity = float(input("Enter Quantity (kg): "))

    if quantity <= 0:
        print("Invalid Quantity")
        return

    date = input("Enter Collection Date: ")

    status = input("Collected/Pending: ").title()

    if status not in ["Collected", "Pending"]:
        print("Invalid Status")
        return

    record = {
        "ID": id,
        "Area": area,
        "Type": type,
        "Quantity": quantity,
        "Date": date,
        "Status": status
    }

    collections.append(record)
    save_collections()

    print("Collection Added Successfully!")

def display_collection():

    if len(collections) == 0:
        print("No Records Found")
        return

    for record in collections:
        print(record)

def search_collection():

    value = input("Enter ID or Area: ").lower()
    found = False

    for record in collections:

        if record["ID"].lower() == value or \
                record["Area"].lower() == value:

            print(record)
            found = True

    if not found:
        print("Record Not Found")

def update_collection():

    id = input("Enter Record ID: ")

    for record in collections:

        if record["ID"] == id:

            # Prevent inconsistent recycling records
            for r in recycling:
                if r["ID"] == id:
                    print("Cannot edit a record with recycling data.")
                    return

            area = input("Enter New Area: ").title()

            print("Waste Types:", waste_types)
            type = input("Enter New Type: ").title()

            if type not in waste_types:
                print("Invalid Type")
                return

            quantity = float(input("Enter New Quantity: "))

            if quantity <= 0:
                print("Invalid Quantity")
                return

            date = input("Enter New Date: ")

            status = input("Collected/Pending: ").title()

            if status not in ["Collected", "Pending"]:
                print("Invalid Status")
                return

            record["Area"] = area
            record["Type"] = type
            record["Quantity"] = quantity
            record["Date"] = date
            record["Status"] = status

            save_collections()

            print("Record Updated!")
            return

    print("Record Not Found")

def pending_collection():

    print("Pending Collection Areas:")

    for record in collections:

        if record["Status"] == "Pending":
            print(record["Area"])

def waste_type_wise():

    type = input("Enter Waste Type: ").title()
    total = 0

    for record in collections:

        if record["Type"] == type:

            print(record)

            if record["Status"] == "Collected":
                total += record["Quantity"]

    print("Total Collected:", total, "kg")