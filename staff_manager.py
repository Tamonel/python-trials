import csv
import os

TEXT_FILE = "murdoch .txt"
CSV_FILE = "staff.csv"

def print_murdoch():
    """Read and print the murdoch.txt file."""
    try:
        with open(TEXT_FILE, "r", encoding="utf-8") as f:
            print("\n --- Contents of murdoch.txt ---")
            print(f.read().strip())
    except FileNotFoundError:
        print("murdoch.txt not found.")

def ensure_csv_header():
    """Make sure staff.csv has a header row."""
    if not os.path.exists(CSV_FILE) or os.path.getsize(CSV_FILE) == 0:
        with open(CSV_FILE, "w", newline='', encoding="utf-8") as f:
            writer = csv.writer(f)
            writer.writerow(["id", "name", "department"])

def add_staff():
    """Ask user to add staff members until they choose to stop."""
    with open(CSV_FILE, "a", newline='', encoding="utf-8") as f:
        writer = csv.writer(f)
        while True:
            print("\nEnter staff details (leave ID blank to stop):")
            staff_id = input("  Staff ID: ").strip()
            if not staff_id:
                print("Stopping staff entry.")
                break
            name = input("  Name: ").strip()
            department = input("  Department: ").strip()
            writer.writerow([staff_id, name, department])
            print(f"Added staff member: {staff_id}, {name}, {department}")

def main():
    print_murdoch()
    ensure_csv_header()

    while True:
        print("\n--- Staff Management Menu ---")
        print("1. Add Staff Member")
        print("2. Exit")
        choice = input("Choose an option(1/2): ").strip()
        if choice == '1':
            add_staff()
        elif choice == '2':
            print("Exiting program.")
            break
        else:
            print("Invalid choice. Please enter 1 or 2.")

if __name__ == "__main__":
    main()