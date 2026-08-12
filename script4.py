import time
import random

errors = [
    "SyntaxError: invalid syntax",
    "NameError: name 'x' is not defined",
    "TypeError: unsupported operand type(s)",
    "IndexError: list index out of range",
    "ValueError: invalid literal for int()",
    "KeyError: 'unknown_key'",
    "AttributeError: object has no attribute",
    "ZeroDivisionError: division by zero",
    "ImportError: cannot import name",
    "FileNotFoundError: file does not exist",
    "IndentationError: unexpected indent",
    "ModuleNotFoundError: No module named 'potato'",
]

print("COMPILING PROJECT...")
time.sleep(1)

for i in range(1, 251):
    error = random.choice(errors)

    print(
        f"ERROR {i:03d} | "
        f"main.py:{random.randint(1,999)} | "
        f"{error}"
    )

    time.sleep(0.02)

print("\n")
print("CRITICAL FAILURE")
print("250 ERRORS DETECTED")
print("Program has decided to become sentient.")