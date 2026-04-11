import json
import os

DATA_FILE = "focus_data.json"

def load_data():
    if not os.path.exists(DATA_FILE):
        return {
            "streak": 0,
            "last_date": "",
            "schedule": {},
            "history": [],
            "break_until": "",
            "break_start": "",
            "total_active_days": 0,
            "total_break_days": 0
        }
    with open(DATA_FILE, "r") as file:
        return json.load(file)

def save_data(data):
    with open(DATA_FILE, "w") as file:
        json.dump(data, file, indent=4)
        