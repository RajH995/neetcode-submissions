# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:

        if root == None:
            return []
            
        q = deque([root])

        res = []

        currentlevel = []

        while q:
            l = len(q)
            currentlevel = []

            for _ in range(l):
                
                curr = (q.popleft())

                currentlevel.append(curr.val)

                if curr.left != None:
                    q.append(curr.left)
                if curr.right != None:
                    q.append(curr.right)
            
            res.append(currentlevel)
        
        return res
            
            




        