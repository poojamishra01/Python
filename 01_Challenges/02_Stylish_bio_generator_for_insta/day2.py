import textwrap

name = input("Enter your Name: ").strip()
profession = input("Enter your profession: ").strip()
passion = input("Enter your passion or goal: ").strip()
emoji = input("Enter your favourite emoji: ").strip()
website = input("Enter your website: ").strip()

print("\nPlease pick one of the styles: \n")
print("1. simple lines\n")
print("2. Vertical flair\n")
print("3 emoji Sandwich\n")

choice = input(" Please enter your choice: (1 / 2 /3): ")

def generate_bio(style):
    if style == "1":
        return f"{emoji} {name} | \n {profession} \n ❤️{passion} | {website}"
    elif style == "2":
        return f"🙈 {name} \n {profession} \n {passion}🔥 \n {emoji} {website}"
    elif style == "3":
        return f"{emoji*5}\n {name} \n {profession} \n {passion} \n {website}\n{emoji*5}"


insta_bio = generate_bio(choice)

border = "*" * 50

print(textwrap.dedent(f"{border}\n{insta_bio}\n{border}"))

save_text = input("Do you want to save this bio in a txt file?(y/n) : ").lower()

if save_text == "y":
    filename= f"{name.lower().replace(' ','_')}_bio.txt"
    with open(filename, "w") as f:
        f.write(textwrap.dedent(f"{border}\n{insta_bio}\n{border}"))
