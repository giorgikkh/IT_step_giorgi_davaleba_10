import string


def count_words(sentence: str) -> dict:
    """აბრუნებს ლექსიკონს, სადაც გასაღები სიტყვაა, მნიშვნელობა კი მისი გამოყენების რაოდენობა.
    დიდი და პატარა ასოები არ განირჩევა."""
    result = {}
    for word in sentence.lower().split():
        word = word.strip(string.punctuation)
        if word:
            result[word] = result.get(word, 0) + 1
    return result


if __name__ == "__main__":
    text = input("შეიყვანეთ წინადადება: ")
    print(count_words(text))