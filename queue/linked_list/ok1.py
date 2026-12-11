class node:
    def __init__(self,data):
        self.data = data
        self.next = None


class que:

    def __init__(self):
        self.head = None

    def enqueue(self,data):
        nw = node(data)

        if not self.head:
            self.head = nw
            return


        temp  = self.head
        while temp.next:
            temp = temp.next

        temp.next = nw

    def dequeue(self):
        if not self.head:
            print("underflow")
            return
        self.head = self.head.next

    def peek_front(self):
        if not self.head:
            print("underflow")
            return
        print(self.head.data)

    def peek_rear(self):
        if not self.head:
            print("underflow")
            return
        temp = self.head
        while temp:
            temp = temp.next

        print(temp.data)
        

