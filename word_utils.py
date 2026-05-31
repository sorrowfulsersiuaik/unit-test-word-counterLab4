from collections import Counter
import re

def most_common_word(text: str):
    words = re.findall(r"[а-яёa-z]+", text.lower())
    if not words:
        return None, 0
    return Counter(words).most_common(1)[0]