class node:

    # struct from cpp

    def __init__(self,data):
        self.data = data
        self.next = None

class linkedlist:

    # linked list

    def __init__(self):
        self.head = None

    def append(self,data):
        n = node(data)
        if not self.head:
            self.head = n
            return
        temp = self.head

        while temp.next:
            temp = temp.next

        temp.next = n

    def prepend(self,data):
        n = node(data)
        n.next = self.head
        self.head = n

    def delete_pre(self):
        self.head = self.head.next

    def delete_end(self):
        temp = self.head
        while temp.next.next:
            temp = temp.next

        temp.next = None


    def delete_val(self,data):
        temp = self.head
        while temp.next and temp.next.next:
            if temp.next.data == data :
                temp.next = temp.next.next
                return
            temp = temp.next

        return False









