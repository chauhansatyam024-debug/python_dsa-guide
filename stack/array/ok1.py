class stk:
    def __init__(self):
        self.arr = []
        self.top = -1

    def push(self,data):
        self.top +=1
        self.arr[self.top] = data

    def pop(self):
        if self.top == -1:
            print("underflow")
            return
        self.top -=1

