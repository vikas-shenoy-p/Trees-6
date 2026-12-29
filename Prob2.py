# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def rangeSumBST(self, root: TreeNode | None, low: int, high: int) -> int:
        #Range Sum of BST - return the sum of all node values in the INCLUSIVE range [low, high]
        #all versions: TC O(n) worst case (every node in range), SC O(h) recursion
        #BST pruning in all of them: go left only if root.val>=low (left side has smaller values),
        #go right only if root.val<=high (right side has bigger values) -> skips whole subtrees out of range
        #(> and < would also work with unique values and skip one extra visit; >= and <= also handle duplicates)
        #pre/in/post only changes WHERE we process the current node: before, between, or after the children


        #Method 1 - Void + global, PREORDER (node -> left -> right)
        # res=0
        # def helper(root):
        #     nonlocal res #needed because res is reassigned
        #     #base
        #     if not root: return
        #     #logic
        #     if low<=root.val<=high: #process node FIRST
        #         res+=root.val
        #     if root.val>=low: #conditional recursion
        #         helper(root.left)
        #     if root.val<=high: #conditional recursion
        #         helper(root.right)
        # helper(root)
        # return res


        #Method 2 - Void + global, INORDER (left -> node -> right)
        #inorder on a BST visits values in sorted order
        # res=0
        # def helper(root):
        #     nonlocal res
        #     #base
        #     if not root: return
        #     #logic
        #     if root.val>=low:#conditional recursion
        #         helper(root.left)
        #     if low<=root.val<=high: #process node BETWEEN the children
        #         res+=root.val
        #     if root.val<=high:#conditional recursion
        #         helper(root.right)
        # helper(root)
        # return res


        #Method 3 - Void + global, POSTORDER (left -> right -> node)
        # res=0
        # def helper(root):
        #     nonlocal res
        #     #base
        #     if not root: return
        #     #logic
        #     if root.val>=low:#conditional recursion
        #         helper(root.left)
        #     if root.val<=high:#conditional recursion
        #         helper(root.right)
        #     if low<=root.val<=high: #process node LAST
        #         res+=root.val
        # helper(root)
        # return res


        #Method 4 - Int based, PREORDER: each call returns the sum of its subtree's in-range values
        #no global, no nonlocal -> answer flows back up through return values
        # def helper(root):
        #     #base
        #     if not root: return 0 #empty subtree contributes nothing
        #     #logic
        #     curr=0
        #     left=0
        #     right=0
        #     if low<=root.val<=high: #node FIRST
        #         curr+=root.val
        #     if root.val>=low:#conditional recursion
        #         left=helper(root.left)
        #     if root.val<=high:#conditional recursion
        #         right=helper(root.right)
        #     return curr+left+right
        # return helper(root)


        #Method 5 - Int based, INORDER
        # def helper(root):
        #     #base
        #     if not root: return 0
        #     #logic
        #     curr=0
        #     left=0
        #     right=0
        #     if root.val>=low:#conditional recursion
        #         left=helper(root.left)
        #     if low<=root.val<=high: #node BETWEEN the children
        #         curr+=root.val
        #     if root.val<=high:#conditional recursion
        #         right=helper(root.right)
        #     return curr+left+right
        # return helper(root)


        #Method 6 - Int based, POSTORDER
        # def helper(root):
        #     #base
        #     if not root: return 0
        #     #logic
        #     curr=0
        #     left=0
        #     right=0
        #     if root.val>=low:#conditional recursion
        #         left=helper(root.left)
        #     if root.val<=high:#conditional recursion
        #         right=helper(root.right)
        #     if low<=root.val<=high: #node LAST, after both children are done
        #         curr+=root.val
        #     return curr+left+right
        # return helper(root)

        #Method 9 - BFS (level order) with a queue - TC O(n) worst case, SC O(w) w = max width of the tree
        #order doesn't matter for a sum, so any traversal works. 
        # if not root: return 0
        # q=deque()
        # q.append(root)
        # res=0
        # while q:
        #     curr=q.popleft()
        #     if low<=curr.val<=high:
        #         res+=curr.val
        #     if curr.left and curr.val>=low: 
        #         q.append(curr.left)
        #     if curr.right and curr.val<=high: 
        #         q.append(curr.right)
        # return res
        
        #Method 10 - Iterative PREORDER (node -> left -> right) with a stack - TC O(n), SC O(h) stack
        #pop a node, process it, then push its children. Stack is LIFO -> push RIGHT first so LEFT is popped first
        #(for a sum the order doesn't matter, but this keeps it a true preorder)
        # if not root: return 0 #guard: pushing None would crash on curr.val
        # st=[]
        # res=0
        # st.append(root)
        # while st:
        #     curr=st.pop() #process node FIRST
        #     if low<=curr.val<=high:
        #         res+=curr.val
        #     if curr.right: #pushed right next -> popped after left
        #         st.append(curr.right)
        #     if curr.left: #pushed left last,after right -> popped next
        #         st.append(curr.left)
        # return res

        #Method 11 - Iterative INORDER (left -> node -> right) with a stack - TC O(n), SC O(h) stack
        #inorder on a BST = sorted order. The stack replaces the recursion's call stack
        st=[] #start EMPTY: the inner loop pushes the root itself
        res=0
        while root or st: #root = next subtree to explore, st = nodes waiting to be processed
            while root: #go as far left as possible, pushing each node on the way
                st.append(root) #PUSH first (so we never push None)...
                root=root.left #...THEN move left
            curr=st.pop() #leftmost unvisited node = next in sorted order
            if low<=curr.val<=high: #process node BETWEEN its left and right subtrees
                res+=curr.val
            root=curr.right #then explore its right subtree the same way (root is None after the inner loop, so use curr)
        return res
