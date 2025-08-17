import re
from collections import Counter
text = input("Введите текст:\n")
words = [word.lower() for word in re.findall(r'\w+', text, flags=re.UNICODE)]
word_counts = Counter(words)
for word, count in sorted(word_counts.items(), key=lambda x: x[1], reverse=True):
    print(f"{word}: {count}")
