s = "egg"
t = "add"
def isomorphic_string(s,t):
    s_to_t = {}

    t_to_s = {}

    for i in range(len(s)):
        s_Word = s[i]
        t_letter = t[i]
        if s_Word in s_to_t and s_to_t[s_Word] != t_letter:
            return False
        if t_letter in t_to_s and t_to_s[t_letter] != s_Word:
            return False
        s_to_t[s_Word]=t_letter
        t_to_s[t_letter]=s_Word
    return True
       
assert isomorphic_string(["apple", "banana", "apple", "banana"], "abab") is True

# Same letter, different words
assert isomorphic_string("cjbd", "abab") is False