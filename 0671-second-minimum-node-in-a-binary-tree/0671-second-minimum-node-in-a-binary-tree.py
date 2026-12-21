class Solution:
    def findSecondMinimumValue(self, root):
        if not root:
            return -1

        min_val = root.val
        sec = float('inf')
        stack = [root]

        while stack:
            node = stack.pop()
            if not node or node.val >= sec:
                continue
            if min_val < node.val < sec:
                sec = node.val
            if node.left:
                stack.append(node.left)
            if node.right:
                stack.append(node.right)

        return int(sec) if sec < float('inf') else -1