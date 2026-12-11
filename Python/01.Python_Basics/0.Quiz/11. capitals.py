sentence = "Hello world From Python"

def count_capitals(sentence):
    sentence = sentence.split()
    count = 0

    for i in sentence:
        if i[0].isupper():
            count +=1
    return count


print(count_capitals(" "))