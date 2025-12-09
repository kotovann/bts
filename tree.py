class TreeNode:
    def __init__(self, key, value, parent):
        self.key = key
        self.value = value
        self.left = None
        self.right = None
        self.parent = parent

class BinarySearchTree:
    def __init__(self):
        self.root = None
        
    def insert(self, key, value, node=None):
        if not self.root:
            self.root = TreeNode(key, value, parent=None)
            return
        if not node:
            node = self.root
        else:
            if key < node.key:
                if node.left:
                    self.insert(key, value, node.left)
                else:
                    node.left = TreeNode(key, value, parent=node)
            else:
                if node.right:
                    self.insert(key, value, node.right)
                else:
                    node.right = TreeNode(key, value, parent=node)

    def search(self, key, node=None):
        if not self.root:
            return None
        if not node:
            node = self.root
        if not node:
            return None
        else:
            if key == node.key:
                return node
            if key > node.key:
                return self.search(key, node.right)
            else:
                return self.search(key, node.left)
            
    def delete(self, key, node=None):
        # if self.search(key):
        pass    

    def height(self, node=None):
        if not node:
            node = self.root
        if not node:
            return 0
        return 1 + max(self.height(node.left), self.height(node.right))

    def is_balanced(self, node=None):
        if not node:
            node = self.root
        if not node:
            return True
        left_height = self.height(node.left)
        right_height = self.height(node.right)
        if abs(left_height - right_height) > 1:
            return False
        return self.is_balanced(node.left) and self.is_balanced(node.right)
        