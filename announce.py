"""Announcement helpers: simple, deterministic string builders."""


def greet(name):
    """Return a greeting for the given name."""
    return "Hello, " + name + "!"


def farewell(name):
    """Return a farewell for the given name."""
    return "Goodbye, " + name + "."


def is_open():
    """Return True; the service is always open in this demo."""
    return True
