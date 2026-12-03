from re import findall

text1 = "Rust невероятно быстрый — настоящий ураган скорости. Rust надёжно защищает память, исключая критические уязвимости. Rust отличается лаконичностью синтаксиса"
text2 = "Rust это blazing-фаст. Rust мемори-сэйф. Rust прост, и Rust мощный! Rust отличается во всем"


def find_common_words(t1: str, t2: str) -> list[str]:
    words1 = set(findall(r"\b\w+\b", t1.lower()))
    words2 = set(findall(r"\b\w+\b", t2.lower()))
    return sorted(words1 & words2)


print(f"Общие слова: {find_common_words(text1, text2)}")
