class Solution:
    def recoverTree(self, root) -> None:
        nodes = []
        values = []

        def inorder(node):
            if not node:
                return
            inorder(node.left)
            nodes.append(node)
            values.append(node.val)
            inorder(node.right)

        inorder(root)
        values.sort()

        for node, val in zip(nodes, values):
            node.val = val