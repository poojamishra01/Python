def encrypt(message, key):
    result = ""
    for char in message:
        if char.isalpha():
            base = ord('A') if char.isupper() else ord('a')
            shifted = (ord(char)-base+key) % 26 + base
            result += chr(shifted)
        else:
            result += char
    return result

def decrypt(message,key):
    return encrypt(message,-key)


choice = input("Do you want to (E)ncrypt or (D)ecrypt a message.(E/D) : ").upper()

if choice == 'E':
    message = input("Enter the message that you want to encrypt : ").strip()
    key = int(input("Enter the key b/w 1 and 26 : "))

    encrypted_message = encrypt(message,key)
    print(f"Encrypted message : {encrypted_message}")

elif choice == 'D':
    message = input("Enter the message that you want to decrypt : ").strip()
    key = int(input("Enter the key b/w 1 and 26 : "))

    derypted_message = decrypt(message,key)
    print(f"Decrypted message : {derypted_message}")