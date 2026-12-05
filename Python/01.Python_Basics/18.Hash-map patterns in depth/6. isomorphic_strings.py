s = "egg"
t = "add"

s_to_t = {}

t_to_s = {}

for i in range(len(s)):
    s = s[i]
    t = t[i]
    if s in s_to_t and s[i] != t:
        print(True)
    s[i] = t
print(s_to_t)