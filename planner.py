# planner.py

days_of_week = [ "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday" ]

weekly_schedule = {day: [] for day in days_of_week}


def add_activity(day, name, start_time, end_time):
    if day not in weekly_schedule:
        return f"Invalid day: {day}"

    for existing_name, existing_start, existing_end in weekly_schedule[day]:
        if not (end_time <= existing_start or start_time >= existing_end):
            return (
                f"Conflict with {existing_name} "
                f"from {existing_start} to {existing_end}"
            )

    weekly_schedule[day].append((name, start_time, end_time))
    return f"Added {name} on {day} from {start_time} to {end_time}"


def print_schedule():
    for day in days_of_week:
        print(f"\n{day}:")
        activities = sorted(weekly_schedule[day], key=lambda x: x[1])
        if not activities:
            print("  No activities")
        for name, start, end in activities:
            print(f"  {start}–{end}: {name}")
