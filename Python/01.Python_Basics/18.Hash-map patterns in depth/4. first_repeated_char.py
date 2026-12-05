a = 'abacdc'

seen = set()
for chr in a:
    if chr not in seen:
        seen.add(chr)
    else:
        print(chr)
print(seen)

def first_repeated_char(a):

    seen = set()

    for chr in a:
        if chr not in seen:
            seen.add(chr)
        else:
            return chr
    return None