class que_arr:

    def __init__(self):
        self.arr = []
        self.front = -1
        self.rear = -1

    def enque(self,data):
        self.front +=1
        self.arr[self.front] = data

    def deque(self):
        if self.front <=-1:
            print("underflow")
            return
        self.rear +=1
        self.arr[self.rear] = 0

    


