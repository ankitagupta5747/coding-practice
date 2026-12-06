class Solution:
    def recoverTree(self, root):
        arr = []

        def inorder(node):
            if not node:
                return

            inorder(node.left)
            arr.append(node)
            inorder(node.right)

        inorder(root)

        first = None
        second = None

        for i in range(len(arr) - 1):
            if arr[i].val > arr[i + 1].val:
                if first is None:
                    first = arr[i]

                second = arr[i + 1]

        first.val, second.val = second.val, first.val