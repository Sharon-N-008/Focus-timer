import datetime
from data.storage import load_data, save_data

def set_break():
    data = load_data()
    days = int(input("Enter break days: "))
    today = datetime.date.today()

    data["break_start"] = str(today)
    data["break_until"] = str(today + datetime.timedelta(days=days))
    data["total_break_days"] += days

    save_data(data)
    print(f" Break set until {data['break_until']}")