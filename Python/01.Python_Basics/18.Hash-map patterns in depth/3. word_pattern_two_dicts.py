# def follows_pattern(pattern, words):
#     letter_to_word = {}
#     word_to_letter = {}

#     for i in range(len(pattern)):
#         letter = pattern[i]
#         word = words[i]

#         if letter in letter_to_word and letter_to_word[letter] != word:
#             return False
#         if word in word_to_letter and word_to_letter[word] != letter:
#             return False

#         letter_to_word[letter] = word
#         word_to_letter[word] = letter

#     return True


# print(follows_pattern("abba", ["dog", "cat", "cat", "dog"]))
# print(follows_pattern("abba", ["dog", "cat", "cat", "fish"]))
# print(follows_pattern("ab", ["dog", "dog"]))

words =  ['apple','banana','apple', 'chery']
letters = "abab"

def follows_pattern(words, letters):
    if len(words) < len(letters) or len(letters)< len(words):
        return False
    word_to_letter = {}
    letter_to_word = {}


    for i in range(len(letters)):
        # print(i, letters[i])
        # print(words[i])
        if words[i] in word_to_letter and word_to_letter[words[i]] != letters[i]:
            return False
        if letters[i] in letter_to_word and letter_to_word[letters[i]] != words[i]:
            return False
        word_to_letter[words[i]] = letters[i]
        letter_to_word[letters[i]] = words[i]
    return True

assert follows_pattern(["apple", "banana", "apple", "banana"], "abab") is True

# Same letter, different words
assert follows_pattern(["apple", "banana", "apple", "cherry"], "abab") is False

# Same word, different letters
assert follows_pattern(["apple"], "abba") is False

assert follows_pattern(["apple"], "a") is True