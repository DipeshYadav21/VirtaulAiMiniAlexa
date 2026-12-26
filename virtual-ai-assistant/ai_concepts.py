"""Educational demonstrations of rule-based AI and a simple perceptron."""


def recommend_activity():
    """Recommend an activity using the current hour and explicit rules."""
    from datetime import datetime

    hour = datetime.now().hour

    # This is rule-based decision logic, not a trained ML classifier.
    if 5 <= hour < 11:
        return "It's morning. You could have breakfast and plan your day."
    elif 11 <= hour < 15:
        return "It's around midday. You could take a lunch break."
    elif 15 <= hour < 19:
        return "It's afternoon. You could study, work, or take a short break."
    elif 19 <= hour < 22:
        return "It's evening. You could relax or spend time on a hobby."
    return "It's late. Consider resting and getting ready for sleep."


def step_activation(weighted_sum):
    """Return 1 when the weighted sum is positive; otherwise return 0."""
    return 1 if weighted_sum > 0 else 0


def perceptron_demo():
    """Run a fixed-weight perceptron example (no model training occurs)."""
    print("\nAssistant: Simple Perceptron Demonstration")
    print("Enter two numeric inputs. Example: 1 and 0.")

    try:
        input_one = float(input("Input 1: "))
        input_two = float(input("Input 2: "))
    except ValueError:
        print("Assistant: Please enter valid numbers. Returning to the main menu.")
        return

    # Fixed values are used only to demonstrate a neuron's calculation.
    weight_one = 0.5
    weight_two = -0.4
    bias = 0.1

    weighted_sum = (input_one * weight_one) + (input_two * weight_two) + bias
    output = step_activation(weighted_sum)

    print(f"Weighted sum = ({input_one} × {weight_one}) + "
          f"({input_two} × {weight_two}) + {bias} = {weighted_sum:.2f}")
    print(f"Step activation output = {output}")
    print("Note: This is a hand-coded perceptron demonstration, not a trained neural network.")
