data = "A man, a plan, a canal: Panama"


def is_palindrome(data):
    d = []
    for i in data:
        if i.isalnum():
            d.append(i.lower())


    d1="".join(d)
    return d1 == d1[::-1]

print(is_palindrome("race a car"))
assert is_palindrome("race a car") == False