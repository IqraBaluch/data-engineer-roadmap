class Stack:

    def __init__(self):
        self.items = []

    def push(self,item):
        self.items.append(item)


    def pop(self):
        return self.items.pop()

    def peek(self):
        return self.items[-1]
    def is_empty(self):
        if len(self.items) == 0:
            return True
        else:
            return False

    def size(self):
        return len(self.items)

    def __len__(self):
        return len(self.items)

# stk_obj = Stack()
# stk_obj.push(4)
# stk_obj.push(5)
# if stk_obj.is_empty():
#     print("The stack is empty.")
# else:
#     print("Top item:", stk_obj.peek())
#     print("Removed:", stk_obj.pop())
# print("Size of stack is: ",stk_obj.size())

s = Stack()
s.push(10)
s.push(20)
s.push(30)
s.pop()
print(len(s))
