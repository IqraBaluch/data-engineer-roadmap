class MyQueue:

    def __init__(self):
        self.stack_in = []
        self.stack_out = []

    def push(self, item):
        self.stack_in.append(item)

    def pop(self):
        if len(self.stack_out) ==0:
            while len(self.stack_in) !=0:
                remove = self.stack_in.pop()
                self.stack_out.append(remove)
        return self.stack_out.pop()

    def peek(self):
        if len(self.stack_out) ==0:
            while len(self.stack_in) >0:
                remove = self.stack_in.pop()
                self.stack_out.append(remove)
        return self.stack_out[-1]
    def empty(self):
        return len(self.stack_out) == 0 and len(self.stack_in) ==0

que_obj =  MyQueue()

que_obj.push(5)
que_obj.push(9)

print(que_obj.stack_in)

que_obj.pop()
print(que_obj.stack_out)

print(que_obj.pop())
print(que_obj.stack_out)




q = MyQueue()
q.push(1)
q.push(2)
assert q.peek() == 1
assert q.pop() == 1
assert q.empty() == False
assert q.pop() == 2
assert q.empty() == True