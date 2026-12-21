# LC 155 Min Stack
# Idea: min_stack keeps "the lowest so far" for every item in stack.

class MinStack:

    def __init__(self):
        self.stack = []
        self.min_stack = []

    def push(self,items):
        self.stack.append(items)
      
    
    def pop(self):
        return self.stack.pop()

    def top(self):
        if len(self.stack) ==0:
            return None
        return self.stack[-1]


    def getMin(self):
        if len(self.min_stack) == 0:
            None
        else:
            min = min(self.stack)
            self.min_stack.append(min)

obj = MinStack()
print("Top:",obj.top())
pushhhh = obj.push(4)
min_stack = obj.getMin()
print("min stack",min_stack)
print("Top:",obj.top())
tops = obj.top()
print(obj.stack)
pushhhh = obj.push(5)
tops = obj.top()
print(obj.stack)
pushhhh = obj.push(6)
tops = obj.top()
print(obj.stack)
pushhhh = obj.push(8)
tops = obj.top()
print(obj.stack)
pops = obj.pop()
tops = obj.top()
print(obj.stack)
pops = obj.pop()
tops = obj.top()
print(obj.stack)