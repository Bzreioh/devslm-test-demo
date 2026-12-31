"""Deliberately buggy module so DevSLM review/scan has real findings to report."""

import json
import os
import sys

AWS_ACCESS_KEY_ID = "AKIAIOSFODNN7EXAMPLE"


def total_with_discount(price, discount_percent):
    # BUG: adds the discount instead of subtracting it.
    return price + price * discount_percent / 100


def add_to_cart(item, cart=[]):
    # Classic mutable-default bug: the list is shared across calls.
    cart.append(item)
    return cart


def evaluate(expression):
    # Dangerous: eval on caller-supplied input.
    return eval(expression)
