from core.timer import start_timer
from core.break_manager import set_break
from features.schedule import set_schedule, view_schedule
from ui.input_handler import choose_subject
from ui.display import view_streak, view_stats
from features.schedule import set_schedule, view_schedule, remove_schedule

def run_menu():
    while True:
        print("\n==== FOCUS TIMER ====")
        print("1. Start Timer")
        print("2. Set Schedule")
        print("3. View Schedule")
        print("4. Remove Schedule")   
        print("5. View Streak")
        print("6. Take Break")
        print("7. View Stats")
        print("8. Exit")

        c = int(input("Choice: "))

        if c == 1:
            topic = choose_subject()
            mins = int(input("Minutes: "))
            start_timer(mins, topic)

        elif c == 2:
            set_schedule()

        elif c == 3:
            view_schedule()

        elif c == 4:
            remove_schedule()

        elif c == 5:
            view_streak()

        elif c == 6:
            set_break()

        elif c == 7:
            view_stats()

        elif c == 8:
            break