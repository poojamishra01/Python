import datetime

name = input("What is your name ?").strip()
age = input("How old are you ?").strip()
city = input("Which city do you live in ?").strip()
profession = input("what is your profession ?").strip()
hobby = input("What is your favourite hobby ?").strip()

self_intro_message = (
    f"Hi! My name is {name}. I am {age} years old. I live in {city}." 
    f"\nI work as a {profession}. I enjoy {hobby} in my free time. "
    f"\nNice to meet you !"
)

today_date = datetime.date.today().isoformat()

self_intro_message += f"\nLogged on {today_date}\n"

border = "*"*80

print(f"{border}\n{self_intro_message}\n{border}")
