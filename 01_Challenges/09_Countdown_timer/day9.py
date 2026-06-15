import time

try:
    while True:
        seconds = int(input("Enter time⏰ in seconds: "))
        if seconds < 1:
            print("time should be positive value only ")
            continue
        else:
            break
    

    print("⏰Timer started ....")

    for remaining in range(seconds, 0, -1):
        mins,secs = divmod(remaining,60)
        timeformat = f"{mins:02} {secs:02}"
        print(f"Remaining time : {timeformat}", end = "\r")
        time.sleep(1)
    print("\nTimer stoppped !")
except ValueError:
    print("Please provide valid time in seconds")