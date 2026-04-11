from data.storage import load_data

def view_streak():
    data = load_data()
    print(f"\n Streak: {data['streak']}")

def view_stats():
    data = load_data()
    print(f" Active Days: {data['total_active_days']}")
    print(f" Break Days: {data['total_break_days']}")