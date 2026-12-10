class node:
    def __init__(self,data):
        self.data = data
        self.left = None
        self.right = None


class binary_st:

    def __init__(self):
        self.root = None

    def insertion(self,root : node | None ,data : int) -> node:
        if not root:
            return node(data)

        if data < root.data:
            root.left = self.insertion(root.left,data)
        else:
            root.right = self.insertion(root.right,data)

        return root

    def inorder(self,root : node | None):
        if not root:
            return
        self.inorder(root.left)
        print(root.data)
        self.inorder(root.right)

    def postorder(self,root : node | None):
        if not root:
            return
        self.inorder(root.left)
        self.inorder(root.right)
        print(root.data)

    def preorder(self,root:node|None):
        if not root:
            return
        print(root.data)
        self.inorder(root.left)
        self.inorder(root.right)





# root : node | None , root can either be node or None


tree = binary_st()

a = [2,345,325,21523,5,235,2,4,24,2523,52,5235,2,52,521,5,25,2,52,5,25,2,5432,5,25,235,21,5,2154,12,52,52,5,5,25,32525,2,5]
for i in a:
    tree.root = tree.insertion(tree.root,i)

tree.inorder(tree.root)
