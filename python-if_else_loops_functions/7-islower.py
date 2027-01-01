#!/usr/bin/python3
def islower(c):
    try:
        if "a" <= c <= "z":
            return True
        return False
    except ValueError:
        return "Traceback (most recent call last):"
