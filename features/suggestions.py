def smart_suggestions(topic, minutes):
    print("\n Suggestions:")

    if minutes <= 25:
        print("- Focus on one goal")
    elif minutes <= 60:
        print("- Divide time into study + practice")
    else:
        print("- Take breaks every 25 mins")