class node:
    def __init__(self,data):
        self.data = data
        self.prev = None
        self.next = None

class dll:
    def __init__(self):
        self.head = None
        self.tail = None

    def insertion_end(self,data):
        nw = node(data)
        if not  self.head:
            self.head = self.tail = nw
            return
        self.tail.next = nw
        nw.prev = self.tail
        self.tail = nw


    def insertion_hd(self,data):
        nw = node(data)
        if not self.head:
            self.head = self.tail = nw
            return
        nw.next = self.head
        self.head.prev = nw
        self.head = nw



    def deletion_head(self):
        if not self.head:
            return

        self.head = self.head.next

        if not self.head:
            self.head.prev = None
        else:
            self.tail = None

    def deletion_tail(self):

        if not self.tail:
            return
        self.tail = self.tail.prev

        if not self.tail:
            self.tail.next = None
        else:
            self.head = None






