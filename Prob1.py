from collections import deque

class Solution:
    def verticalOrder(self, root: Optional[TreeNode]) -> list[list[int]]:
        #Binary Tree Vertical Order Traversal
        #root is col 0, left child is col-1, right child is col+1. Return nodes column by column (left to right),
        #within a column top to bottom, and if same row + same col, left to right
        #eg:      3
        #        / \
        #       9   20
        #          /  \
        #         15   7      -> [[9],[3,15],[20],[7]]
        if not root: return []


        #Method 1 - BFS + column numbers - TC O(n), SC O(n)
        #BFS goes top to bottom, left to right -> nodes get appended to their column in the exact order needed,
        #no sorting. Track min/max col so we can output columns left to right
        #TC: each node pushed/popped once O(n), output loop over cols O(n). SC: queue + map hold up to n nodes
        m={} #col -> list of node values in that col (top to bottom, left to right)
        q=deque()
        q.append((root,0)) #(node, col)
        mincol=maxcol=0
        while q:
            node,col=q.popleft()
            m.setdefault(col,[]).append(node.val)
            mincol=min(mincol,col)
            maxcol=max(maxcol,col)
            if node.left:
                q.append((node.left,col-1)) #left child: one col to the left
            if node.right:
                q.append((node.right,col+1)) #right child: one col to the right
        res=[]
        for c in range(mincol,maxcol+1): #a child's col is always 1 away from its parent's -> no gaps between min and max
            res.append(m[c])
        return res


        #Method 2 - DFS + (row, col), then sort each column by row - TC O(n log n), SC O(n)
        #DFS doesn't go top to bottom (it goes deep on the left first), so a lower node can reach a column
        #before a higher one -> store the row too and sort each column by row
        #RELIES ON A STABLE SORT: same row + same col keep preorder's left-before-right order only because
        #Python's sort (Timsort) is stable
        #TC: dfs O(n) + sorting columns, worst O(n log n) if many nodes share a column. SC: map O(n) + recursion O(h)
        # m={} #col -> list of (row, val)
        # mincol=maxcol=0
        # def dfs(node,row,col):
        #     nonlocal mincol,maxcol #needed because they're reassigned
        #     #base
        #     if not node: return
        #     #logic
        #     m.setdefault(col,[]).append((row,node.val))
        #     mincol=min(mincol,col)
        #     maxcol=max(maxcol,col)
        #     dfs(node.left,row+1,col-1) #left child: one row down, one col left
        #     dfs(node.right,row+1,col+1) #right child: one row down, one col right
        # dfs(root,0,0)
        # res=[]
        # for c in range(mincol,maxcol+1):
        #     m[c].sort(key=lambda x:x[0]) #by row only; stable -> ties keep left-to-right order
        #     res.append([val for row,val in m[c]])
        # return res


        #Method 3 - DFS + (row, visit order, col), sort each column by (row, order) - TC O(n log n), SC O(n)
        #USE THIS IF THE INTERVIEWER SAYS "you can't assume the sort is stable":
        #with an unstable sort, two nodes with the same row + same col could get swapped -> wrong left-to-right order.
        #Fix: give every node a visit counter. Preorder visits left before right, so for same row + same col the
        #one visited first is the left one. With (row, order) as the key no two entries ever tie,
        #so the result is the same whether the sort is stable or not
        #(inserting at the right index with bisect also works, but inserting into a list is O(k) -> O(n^2) worst case)
        #TC: dfs O(n) + sorting columns O(n log n). SC: map O(n) + recursion O(h)
        # m={} #col -> list of (row, order, val)
        # mincol=maxcol=0
        # order=0 #visit counter -> tiebreaker so we don't depend on a stable sort
        # def dfs(node,row,col):
        #     nonlocal mincol,maxcol,order #needed because they're reassigned
        #     #base
        #     if not node: return
        #     #logic
        #     m.setdefault(col,[]).append((row,order,node.val))
        #     order+=1
        #     mincol=min(mincol,col)
        #     maxcol=max(maxcol,col)
        #     dfs(node.left,row+1,col-1)
        #     dfs(node.right,row+1,col+1)
        # dfs(root,0,0)
        # res=[]
        # for c in range(mincol,maxcol+1):
        #     m[c].sort() #tuples compare left to right: by row, then by visit order -> no ties
        #     res.append([val for row,order,val in m[c]])
        # return res
