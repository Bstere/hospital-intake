class DoctorNode:
    def __init__(self, name: str):
        self.name = name
        self.left = None
        self.right = None


class DoctorTree:
    def __init__(self):
        self.root = None

    def _find(self, node: 'DoctorNode', target_name: str):
        """Recursively find the node with the given name."""
        if node is None:
            return None
        if node.name == target_name:
            return node
        left_result = self._find(node.left, target_name)
        if left_result:
            return left_result
        return self._find(node.right, target_name)

    def insert(self, parent_name: str, child_name: str, side: str):
        """Insert a doctor node to the left or right of the parent."""
        if self.root is None:
            raise ValueError("Tree is empty. Set the root before inserting.")

        parent = self._find(self.root, parent_name)
        if not parent:
            raise ValueError(f"Parent '{parent_name}' not found in the tree.")
        if side not in ("left", "right"):
            raise ValueError("Side must be 'left' or 'right'.")

        new_node = DoctorNode(child_name)
        if side == "left":
            if parent.left is not None:
                raise ValueError(f"Parent '{parent_name}' already has a left report.")
            parent.left = new_node
        else:
            if parent.right is not None:
                raise ValueError(f"Parent '{parent_name}' already has a right report.")
            parent.right = new_node
        return new_node

    def preorder(self, node: 'DoctorNode'):
        if node is None:
            return []
        result = [node.name]
        result += self.preorder(node.left)
        result += self.preorder(node.right)
        return result

    def inorder(self, node: 'DoctorNode'):
        if node is None:
            return []
        result = []
        result += self.inorder(node.left)
        result.append(node.name)
        result += self.inorder(node.right)
        return result

    def postorder(self, node: 'DoctorNode'):
        if node is None:
            return []
        result = []
        result += self.postorder(node.left)
        result += self.postorder(node.right)
        result.append(node.name)
        return result


#Test
if __name__ == "__main__":
    tree = DoctorTree()
    tree.root = DoctorNode("Dr. Croft")
    tree.insert("Dr. Croft", "Dr. Goldsmith", "right")
    tree.insert("Dr. Croft", "Dr. Phan", "left")
    tree.insert("Dr. Phan", "Dr. Carson", "right")
    tree.insert("Dr. Phan", "Dr. Morgan", "left")

    print(tree.preorder(tree.root))
    # 'Dr. Croft', 'Dr. Phan', 'Dr. Morgan', 'Dr. Carson', 'Dr. Goldsmith']

    print(tree.inorder(tree.root))
    #['Dr. Morgan', 'Dr. Phan', 'Dr. Carson', 'Dr. Croft', 'Dr. Goldsmith']

    print(tree.postorder(tree.root))
    #'Dr. Morgan', 'Dr. Carson', 'Dr. Phan', 'Dr. Goldsmith', 'Dr. Croft']

