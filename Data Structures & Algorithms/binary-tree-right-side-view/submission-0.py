# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def rightSideView(self, root: Optional[TreeNode]) -> List[int]:
        result = []
        if not root: 
            return []
        queue = deque([root])
        
        while queue: 
            current_level_size = len(queue)

            for i in range(current_level_size):
                node = queue.popleft()

                if node.left: 
                    queue.append(node.left)
                if node.right: 
                    queue.append(node.right)

                if i == current_level_size - 1: 
                    result.append(node.val)

        return result