# Virtual AI Assistant (Mini Alexa)

A beginner-friendly, offline, text-based virtual assistant built with Python's standard library. This project follows the supplied Nexbridge Technologies internship PRD.

## Requirements

- Python 3.x
- VS Code or another text editor
- Terminal / PowerShell

No third-party packages, internet connection, API keys, database, or machine-learning frameworks are required.

## Run the project

1. Extract the project ZIP.
2. Open the `virtual-ai-assistant` folder in VS Code.
3. Open a terminal in that folder.
4. Run:

```bash
python main.py
```

On some Windows installations, use `py main.py`.

## Supported commands

| Command | What it does |
|---|---|
| `hello` | Greeting |
| `time` | Current system time |
| `date` | Current system date |
| `calculate 12 + 8` | Calculator (`+`, `-`, `*`, `/`) |
| `quote` | Random motivational quote |
| `joke` | Random joke |
| `fact` | Random fact |
| `game` | Number guessing game |
| `recommend` | Time-based activity recommendation |
| `perceptron` | Simple artificial neuron calculation |
| `help` | Show commands |
| `exit` | End the session |

## Project structure

```text
virtual-ai-assistant/
├── main.py
├── greetings.py
├── datetime_utils.py
├── calculator.py
├── content.py
├── game.py
├── ai_concepts.py
├── help_menu.py
└── README.md
```

## How the assistant works

1. The program asks the user for their name.
2. It repeatedly accepts text commands.
3. It normalizes the command using `lower()` and `strip()`.
4. Keyword and pattern checks route the command to a feature function.
5. The selected function prints a response.
6. `exit`, `quit`, or `bye` ends the loop.

## AI / ML / DL concepts demonstrated

- **Rule-based AI:** fixed `if` / `elif` rules choose responses.
- **Intent recognition:** keywords route text to a command category.
- **Classification analogy:** the time-based recommendation maps the hour to an activity category. It is not a trained classifier.
- **Perceptron:** two inputs are multiplied by fixed weights, added to a bias, and passed through a step activation function. No training takes place.

Important: this project demonstrates foundational concepts. It does **not** train or run a real machine-learning or deep-learning model.

## Manual testing checklist

- [ ] App starts and asks for a name.
- [ ] Name is reused in later messages.
- [ ] `date` and `time` return current system values.
- [ ] `calculate 12 + 8` returns 20.
- [ ] `calculate 5 / 0` shows a friendly error.
- [ ] Invalid calculator input does not crash the app.
- [ ] `quote`, `joke`, and `fact` return predefined content.
- [ ] `game` gives higher/lower hints and ends after the attempt limit.
- [ ] `help` lists commands.
- [ ] Unknown input shows a fallback message.
- [ ] `recommend` returns a time-based suggestion.
- [ ] `perceptron` returns a 0 or 1 output.
- [ ] `exit` closes the program cleanly.

## Notes

- All session data is stored in memory and resets when the program closes.
- The date and time come from the computer's system clock.
- The project is intentionally console-only to match the internship specification.
