class Counter:

    def __init__(self):
        self.val = 0


    def increment(self):
        self.val += 1

    def reset(self):
        self.val = 0

    def value(self):

        return self.val

obj = Counter()
obj = Counter()

print(obj.increment())
print(obj.value())
c = Counter()
c.increment()
c.increment()
c.increment()
assert c.value() == 3
c.reset()
assert c.value() == 0
c.increment()
assert c.value() == 1