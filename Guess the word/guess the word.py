words_dictionary = {
    "python": "a programming language",
    "apple": "a fruit",
    "bmw i8": "a BMW car model",
    "mobile": "a thing we use daily"
}

while True:
    user_input = input("Enter the first letter: ").strip().lower()

    matching_words = [
        word for word in words_dictionary
        if word.startswith(user_input)
    ]

    if not matching_words:
        print("No word starts with that letter.")
    else:
        word = matching_words[0]
        print("Hint:", words_dictionary[word])

        guess = input("Guess the word: ").strip().lower()

        if guess == word:
            print("You win!")
        else:
            print("That is not the word. The answer was", word)

    contin = input("Guess another word? (yes/no): ").strip().lower()
    if contin == "no":
        break

