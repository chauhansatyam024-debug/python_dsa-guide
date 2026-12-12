class node:
    def __init__(self,data,next_node = None):
        self.next = next_node
        self.data = data

class stk:
    def __init__(self):
        self.top = None

    def push(self,data):
        self.top = node(data,self.top)

    def pop(self):
        if self.isempty():
            return IndexError("stack underflow")

        x = self.top.data # coz python return pop value

        self.top = self.top.next

        return x

    def peek(self):
        if self.isempty():
            return IndexError("stack is empty")

        return self.top.data

    def isempty(self):
        return self.top is None



s = stk()
print(s.pop())
s.push(10)
s.push(234)
print(s.peek())
print(s.pop())
print(s.peek())
print(s.isempty())



