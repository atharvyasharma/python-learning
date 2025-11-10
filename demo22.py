import random

def choose():
    words = ["python", "jumble", "random", "coding", "program"]
    return random.choice(words)

def jumble(word):
    return "".join(random.sample(word, len(word)))

picked_word = choose()
qn = jumble(picked_word)
print(qn)
