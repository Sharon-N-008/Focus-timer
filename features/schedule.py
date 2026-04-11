import datetime
import time
from core.timer import start_timer
from data.storage import load_data

def set_schedule():
    data = load_data()
    day = input("Enter day: ")
    t = input("Enter time (HH:MM): ")
    data["schedule"][day] = t
    from data.storage import save_data
    save_data(data)
    print(" Schedule saved!")

def view_schedule():
    data = load_data()
    print("\n Schedule:")
    for day, t in data["schedule"].items():
        print(f"{day} at {t}")

def check_schedule():
    while True:
        data = load_data()
        now = datetime.datetime.now()

        if now.strftime("%A") in data["schedule"]:
            if data["schedule"][now.strftime("%A")] == now.strftime("%H:%M"):
                print("\n Scheduled session!")
                start_timer(25, "Scheduled")

        time.sleep(30)
def remove_schedule():
    data = load_data()
    schedule = data.get("schedule", {})

    if not schedule:
        print("No schedules to remove.")
        return

    print("\n Existing Schedules:")
    days = list(schedule.keys())

    for i, day in enumerate(days, 1):
        print(f"{i}. {day} at {schedule[day]}")

    try:
        choice = int(input("Select schedule to remove: "))

        if 1 <= choice <= len(days):
            removed_day = days[choice - 1]
            del schedule[removed_day]

            from data.storage import save_data
            save_data(data)

            print(f"Removed schedule for {removed_day}")
        else:
            print("Invalid choice.")

    except ValueError:
        print("Enter a valid number.")