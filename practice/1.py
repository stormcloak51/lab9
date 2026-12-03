text = "Rust это blazing-фаст. Rust мемори-сэйф. Rust прост, и Rust мощный!"

# очистка и разбиение текста
words = text.lower().replace(".", "").split()
word_freq = {word: words.count(word) for word in set(words)}
most_common = max(word_freq, key=word_freq.get)

print(f"Словарь частот: {word_freq}")
print(f"Самое частоe: {most_common} ({word_freq[most_common]} раз)")

