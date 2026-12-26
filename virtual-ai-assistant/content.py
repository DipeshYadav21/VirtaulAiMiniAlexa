"""Predefined entertainment content and random selection."""

import random

QUOTES = [
    "Great things are done by a series of small things brought together. — Vincent van Gogh",
    "It always seems impossible until it's done. — Nelson Mandela",
    "The secret of getting ahead is getting started. — Mark Twain",
    "Believe you can and you're halfway there. — Theodore Roosevelt",
]

JOKES = [
    "Why did the developer go broke? Because they used up all their cache.",
    "Why do programmers prefer dark mode? Because light attracts bugs.",
    "Why was the computer cold? It left its Windows open.",
    "What is a computer's favorite snack? Microchips.",
]

FACTS = [
    "Honey can remain edible for a very long time when properly sealed and stored.",
    "A day on Venus is longer than its year.",
    "Octopuses have three hearts.",
    "The Eiffel Tower can become slightly taller in hot weather due to thermal expansion.",
]


def get_random_quote():
    """Return one random motivational quote."""
    return random.choice(QUOTES)


def get_random_joke():
    """Return one random joke."""
    return random.choice(JOKES)


def get_random_fact():
    """Return one random fact."""
    return random.choice(FACTS)
