import time
from core.streak import update_streak
from features.suggestions import smart_suggestions
from features.feedback import smart_feedback
from data.storage import load_data, save_data
import datetime

def start_timer(minutes, topic):
    print(f"\n {minutes} min session: {topic}")

    smart_suggestions(topic, minutes)

    for i in range(minutes * 60, 0, -1):
        m, s = divmod(i, 60)
        print(f"\rTime: {m:02}:{s:02}", end="")
        time.sleep(1)

    print("\n Session done!")
    update_streak()

    res = input("Did it go well? (yes/no): ").lower()
    good = res == "yes"

    data = load_data()
    data["history"].append({
        "date": str(datetime.date.today()),
        "topic": topic,
        "duration": minutes,
        "went_good": good
    })
    save_data(data)

    smart_feedback(good, topic)