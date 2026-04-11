import datetime
from data.storage import load_data, save_data

def update_streak():
    data = load_data()
    today = datetime.date.today()
    today_str = str(today)

    if data["last_date"] == today_str:
        print("Already completed session today.")
        return

    yesterday = str(today - datetime.timedelta(days=1))

    if data["last_date"] == yesterday:
        data["streak"] += 1
    else:
        data["streak"] = 1

    data["total_active_days"] += 1
    data["last_date"] = today_str

    save_data(data)
    print(f" Streak: {data['streak']}")