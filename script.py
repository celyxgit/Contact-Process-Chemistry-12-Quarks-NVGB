import time
import sys

lyrics = [
    ("I miss that kind of misery", 0.4),
    ("The kind where you were nice to me", 0.4),
    ("But only in the evening", 0.4),
    ("So I ask, am I just dreaming?", 1.0),
    ("I love you so much that it's dripping", 0),
    ("Dripping from my arms and such", 0.2),
    ("I'm sorry, I know I'm too much", 0.3),
    ("To love, to trust, im nothing but-", 0.4),
    ("I miss that kind of misery", 0.5),
    ("The kind where you were nice to me", 0.5),
    ("But only in the evening", 0.5),
    ("So I ask, am I just dreaming?", 1.0),

]

for line, delay in lyrics:
    for char in line:
        sys.stdout.write(char)
        sys.stdout.flush()
        time.sleep(0.05)

    print()
    time.sleep(delay)

