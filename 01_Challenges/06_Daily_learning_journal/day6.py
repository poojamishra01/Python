import datetime

entry = input("What did you learn today?: ").strip()
rating = input("Rate⭐️ how productive the day was? (1-5): ").strip()

now_time = datetime.datetime.now()
time = now_time.strftime("%Y-%m-%d - %I:%M %p")

with open("learning_journal.txt","a") as f:
    f.write(f"\n{time}\n{entry}\n")
    f.write(f"Rating : {rating}\n")
    f.write("_" * 50)

print("Journal has been saved. thank you !")