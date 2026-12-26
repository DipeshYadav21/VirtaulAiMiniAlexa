"""Greeting and user-name functions."""


def get_user_name():
    """Ask for a name and return a safe fallback if it is blank."""
    name = input("Assistant: Hi! I'm Mini Alexa. What's your name? ").strip()
    return name if name else "there"


def build_greeting(user_name):
    """Build the welcome message using the session user's name."""
    return f"Assistant: Nice to meet you, {user_name}! I'm ready to help."


def build_goodbye(user_name):
    """Build a friendly goodbye message."""
    return f"Assistant: Goodbye, {user_name}! Have a great day."
