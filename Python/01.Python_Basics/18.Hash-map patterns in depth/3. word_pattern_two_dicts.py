def follows_pattern(pattern, words):
    letter_to_word = {}
    word_to_letter = {}

    for i in range(len(pattern)):
        letter = pattern[i]
        word = words[i]

        if letter in letter_to_word and letter_to_word[letter] != word:
            return False
        if word in word_to_letter and word_to_letter[word] != letter:
            return False

        letter_to_word[letter] = word
        word_to_letter[word] = letter

    return True


print(follows_pattern("abba", ["dog", "cat", "cat", "dog"]))
print(follows_pattern("abba", ["dog", "cat", "cat", "fish"]))
print(follows_pattern("ab", ["dog", "dog"]))