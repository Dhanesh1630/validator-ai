def detect_intent(text):

    keywords = [
        "idea",
        "platform",
        "app",
        "startup",
        "tool",
        "website",
        "system"
    ]

    for word in keywords:
        if word in text.lower():
            return "idea"

    return "chat"