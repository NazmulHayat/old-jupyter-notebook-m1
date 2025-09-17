class Node:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None

    def insert(self, new_data):
        if new_data < self.data:
            if self.left:
                self.left.insert(new_data)
            else:
                self.left = Node(new_data)
        else:
            if self.right:
                self.right.insert(new_data)
            else:
                self.right = Node(new_data)
        

    def postorder(self):
        if self.left:
            self.left.postorder()
        if self.right:
            self.right.postorder()
        print(self.data)


binary_tree = Node(27)
binary_tree.insert(24)
binary_tree.insert(15)
binary_tree.insert(25)
binary_tree.insert(31)
binary_tree.insert(32)
binary_tree.insert(30)

binary_tree.postorder()
