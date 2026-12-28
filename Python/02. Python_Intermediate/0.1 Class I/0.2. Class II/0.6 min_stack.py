# LC 155 Min Stack
# Idea: min_stack keeps "the lowest so far" for every item in stack.

class MinStack:

    def __init__(self):
        self.stack = []
        self.min_stack = []

    def push(self,val):
        self.stack.append(val)

        if len(self.min_stack) == 0:
            self.min_stack.append(val)
        else:
           m = min(val, self.min_stack[-1])
           self.min_stack.append(m)
      
    
    def pop(self):
        self.stack.pop()
        self.min_stack.pop()
    

    def top(self):
        if len(self.stack) ==0:
            return None
        return self.stack[-1]


    def getMin(self):
        return self.min_stack[-1]

obj = MinStack()
obj.push(4)
obj.push(6)
obj.push(2)
obj.push(8)
obj.pop()
obj.pop()
print(obj.getMin())