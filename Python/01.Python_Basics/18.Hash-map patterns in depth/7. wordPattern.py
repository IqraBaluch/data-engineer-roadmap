# WIP: LeetCode #290 Word Pattern
pattern = "abba"
s = "dog cat cat dog"
# s = s.split()
# print(s)

def wordPattern(pattern: str, s: str):
    s = s.split()
    # print(s)
    pattern_to_str = {}
    str_to_pattern = {}

    for i in range(len(pattern)):
        if pattern[i] in pattern_to_str and pattern_to_str[pattern[i]] != s[i]:
            return False

        if s[i] in str_to_pattern and str_to_pattern[s[i]] != s[i]:
            return False

        pattern_to_str[pattern[i]] = s[i]
        str_to_pattern[s[i]] = pattern[i]

    return True
print(wordPattern(pattern,s))