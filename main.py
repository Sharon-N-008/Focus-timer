import threading
from features.schedule import check_schedule
from ui.menu import run_menu

if __name__ == "__main__":
    threading.Thread(target=check_schedule, daemon=True).start()
    run_menu()