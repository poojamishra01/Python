import random
import getpass
import string

def password_strength_checker(password):
    issues = []
    if len(password) < 8:
        issues.append("Too weak (leangth should be atleast 8)")
    if not any(char.islower() for char in password):
        issues.append("Lower case character missing")
    if not any(char.isupper() for char in password):
        issues.append("Upper case character missing")
    if not any(char.isdigit() for char in password):
        issues.append("Digit is missing")
    if not any(char in string.punctuation for char in password):
        issues.append("Special character missing")
    return issues

def generate_password(length = 12):
    chars = string.ascii_letters + string.digits + string.punctuation

    password = [random.choice(chars) for _ in range(length)]
    return password


password = getpass.getpass("Enter a Strong password: ")
issues = password_strength_checker(password)

if not issues:
    print("It is a strong password , Accepted ...")
else:
    print("Your passsword is weak :")
    for issue in issues:
        print(f"-{issue}")
    
    print("Suggesting you a strong password - ")
    print("".join(generate_password()))


