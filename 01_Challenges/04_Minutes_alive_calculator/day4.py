def minutes_calculator(age):
    days_in_year = 365.25
    hours_in_day = 24
    minutes_in_hour = 60

    days_age = age * days_in_year
    hours_age = days_age * hours_in_day
    minutes_age = hours_age * minutes_in_hour

    return days_age,hours_age,minutes_age


while True:
    try:
        age = float(input("Enter your age in years: ").strip())
        days, hours, minutes = minutes_calculator(age)
        print("You are approximately:")
        print(f"- {days:,} days old")
        print(f"- {hours:,} hours old")
        print(f"- {minutes:,} minutes old")

        choice= input("\n Do you want to calculate again? (y/n): ").strip().lower()
        if choice != 'y':
            print("GoodBye!")
            break       
    except:
        print("Please enter a valid number for age.")