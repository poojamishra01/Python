emoji_dict = {
    "love": "❤️",
    "happy": "😊",
    "code": "💻",
    "tea": "🍵",
    "music": "🎵",
    "food": "🍕",
}

message = input("Please input your message: ").strip()
updated_words = []
for word in message.split():
    cleaned = word.lower().strip(".,?/!")
    emoji = emoji_dict.get(cleaned)
    if emoji:
        updated_words.append(f"{cleaned} {emoji}")
    else:
        updated_words.append(cleaned)
    
updated_message = " ".join(updated_words)
print(updated_message)