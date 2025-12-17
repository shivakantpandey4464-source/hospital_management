"""In-Memory Hospital Appointment Management CLI

This module provides a simple interactive CLI to add, view, update,
and delete in-memory appointments. It is intentionally lightweight for
demonstration and learning purposes.
"""

from typing import List, Dict


def main() -> None:
    """Run the interactive appointment management CLI."""
    appointments: List[Dict[str, str]] = []  # List to store appointments

    try:
        while True:
            print("\n--- IN-MEMORY HOSPITAL APPOINTMENT MANAGEMENT ---")
            print("1. Add Appointment")
            print("2. View Appointments")
            print("3. Update Appointment")
            print("4. Delete Appointment")
            print("5. Exit")

            try:
                ch = int(input("Enter Your Choice: "))
            except ValueError:
                print("❌ Invalid input; please enter a number.")
                continue

            # Add Appointment
            if ch == 1:
                name = input("Enter Patient Name: ")
                doctor = input("Enter Doctor Name: ")
                date = input("Enter Appointment Date (YYYY-MM-DD): ")
                symptoms = input("Enter Symptoms: ")

                appointment = {
                    "Patient": name,
                    "Doctor": doctor,
                    "Date": date,
                    "Symptoms": symptoms,
                }
                appointments.append(appointment)
                print("✅ Appointment Added Successfully!")

            # View All Appointments
            elif ch == 2:
                if not appointments:
                    print("⚠ No appointments found.")
                else:
                    print("\n--- All Appointments ---")
                    for i, app in enumerate(appointments, start=1):
                        print(
                            f"{i}. Patient: {app['Patient']}, Doctor: {app['Doctor']}, Date: {app['Date']}, Symptoms: {app['Symptoms']}"
                        )

            # Update Appointment
            elif ch == 3:
                if not appointments:
                    print("⚠ No appointments to update.")
                else:
                    for i, app in enumerate(appointments, start=1):
                        print(f"{i}. {app['Patient']} ({app['Date']})")
                    try:
                        index = int(input("Enter appointment number to update: ")) - 1
                    except ValueError:
                        print("❌ Invalid input; please enter a number.")
                        continue
                    if 0 <= index < len(appointments):
                        print("Leave blank if no change.")
                        name = input("Enter new Patient Name: ") or appointments[index]["Patient"]
                        doctor = input("Enter new Doctor Name: ") or appointments[index]["Doctor"]
                        date = input("Enter new Date (YYYY-MM-DD): ") or appointments[index]["Date"]
                        symptoms = input("Enter new Symptoms: ") or appointments[index]["Symptoms"]

                        appointments[index].update({
                            "Patient": name,
                            "Doctor": doctor,
                            "Date": date,
                            "Symptoms": symptoms,
                        })
                        print("✅ Appointment Updated Successfully!")
                    else:
                        print("❌ Invalid appointment number.")

            # Delete Appointment
            elif ch == 4:
                if not appointments:
                    print("⚠ No appointments to delete.")
                else:
                    for i, app in enumerate(appointments, start=1):
                        print(f"{i}. {app['Patient']} ({app['Date']})")
                    try:
                        index = int(input("Enter appointment number to delete: ")) - 1
                    except ValueError:
                        print("❌ Invalid input; please enter a number.")
                        continue
                    if 0 <= index < len(appointments):
                        removed = appointments.pop(index)
                        print(f"✅ Deleted Appointment for {removed['Patient']} on {removed['Date']}")
                    else:
                        print("❌ Invalid appointment number.")

            # Exit
            elif ch == 5:
                print("👋 Exiting... Thank you!")
                break

            else:
                print("❌ Invalid Choice. Please Try Again.")

    except (EOFError, KeyboardInterrupt):
        print("\n👋 Exiting... Goodbye!")


if __name__ == "__main__":
    main()