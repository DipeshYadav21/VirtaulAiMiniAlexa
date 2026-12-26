"""Entry point for Mini Alexa: an offline, rule-based virtual assistant."""

from greetings import get_user_name, build_greeting, build_goodbye
from datetime_utils import get_current_date, get_current_time
from calculator import calculate_from_command
from content import get_random_quote, get_random_joke, get_random_fact
from game import play_guessing_game
from ai_concepts import recommend_activity, perceptron_demo
from help_menu import show_help


def handle_command(command, user_name):
    """Identify the user's intent and call the matching feature."""
    normalized = command.lower().strip()

    if not normalized:
        print("Assistant: Please type a command. Type 'help' to see options.")
    elif normalized in ("hello", "hi", "hey") or normalized.startswith(("hello ", "hi ", "hey ")):
        print(f"Assistant: Hello again, {user_name}! How can I help?")
    elif "time" in normalized:
        print(f"Assistant: The current time is {get_current_time()}.")
    elif "date" in normalized or "day" == normalized:
        print(f"Assistant: Today's date is {get_current_date()}.")
    elif normalized.startswith(("calculate ", "calc ", "solve ")):
        expression = normalized.split(" ", 1)[1] if " " in normalized else ""
        print(f"Assistant: {calculate_from_command(expression)}")
    elif normalized in ("calculator", "calculate", "calc", "solve"):
        print("Assistant: Example: calculate 12 + 8")
    elif "quote" in normalized or "motivation" in normalized:
        print(f"Assistant: {get_random_quote()}")
    elif "joke" in normalized:
        print(f"Assistant: {get_random_joke()}")
    elif "fact" in normalized:
        print(f"Assistant: {get_random_fact()}")
    elif normalized in ("game", "play", "play game", "guess", "guessing game"):
        play_guessing_game()
    elif normalized in ("help", "commands", "menu"):
        show_help()
    elif normalized in ("recommend", "activity", "suggest activity", "what should i do"):
        print(f"Assistant: {recommend_activity()}")
    elif normalized in ("perceptron", "neuron", "ai demo", "dl demo"):
        perceptron_demo()
    elif normalized in ("exit", "quit", "bye", "goodbye"):
        return False
    else:
        print("Assistant: I'm not sure I understood that. Type 'help' to see what I can do.")
    return True


def main():
    """Start the assistant and keep accepting commands until the user exits."""
    print("=" * 48)
    print("          MINI ALEXA - VIRTUAL ASSISTANT")
    print("=" * 48)

    user_name = get_user_name()
    print(build_greeting(user_name))
    print("Assistant: Type 'help' to see available commands.")

    while True:
        try:
            command = input(f"\n{user_name}: ")
        except (EOFError, KeyboardInterrupt):
            print()
            break

        if not handle_command(command, user_name):
            break

    print(build_goodbye(user_name))


if __name__ == "__main__":
    main()
