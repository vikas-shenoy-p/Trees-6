# Definition for a binary tree node.
# class TreeNode(object):
#     def __init__(self, x):
#         self.val = x
#         self.left = None
#         self.right = None

#Serialize and Deserialize Binary Tree
#serialize and deserialize are ALWAYS MIRROR IMAGES: deserialize reads values back in exactly the order
#serialize wrote them -> same traversal (BFS or DFS preorder) and the same '#' marker for null children.
#the '#'s record where the gaps are, which is what lets us rebuild the exact shape
#eg:      1
#        / \
#       2   3
#          / \
#         4   5
#BFS:          "1,2,3,#,#,4,5,#,#,#,#"
#DFS preorder: "1,2,#,#,3,4,#,#,5,#,#"


##Method 1 - BFS (level order) - TC O(n) for both, SC O(n) (string + queue holds up to a whole level)
# class Codec:
#     def serialize(self, root):
#         #walk level by level; write each node's value, and '#' for every missing child
#         if not root: return ''
#         res=[]
#         q=deque()
#         q.append(root)
#         while q:
#             curr=q.popleft()
#             if not curr: #null child -> mark it, nothing to expand
#                 res.append('#')
#                 continue
#             res.append(str(curr.val))
#             q.append(curr.left) #push children even if None, so their '#' gets written
#             q.append(curr.right)
#         return ','.join(res) #join ONCE at the end (inside the loop misses trailing '#'s and is O(n^2))

#     def deserialize(self, data):
#         #mirror of serialize: same BFS order -> the 1st value is the root, then each node takes the next 2
#         #values as its left and right children
#         #WHY A QUEUE and not just 2 pointers (slow = parent, fast = next child value):
#         #slow can walk the values, fast can hand out children - but when slow moves onto a child, that child is
#         #now the parent, and we need the actual NODE we already created for it (to attach its children to it),
#         #not just its value. A map value -> node doesn't work because VALUES CAN REPEAT (two nodes with val 5).
#         #The queue solves this: it holds the real node objects, in the same order slow would visit them.
#         #(a map/list keyed by POSITION instead of value would also work - that's basically what the queue is)
#         if not data: return None
#         vals=data.split(',')
#         q=deque()
#         root=TreeNode(int(vals[0]))
#         q.append(root)
#         i=1 #next value to hand out as a child (the "fast" pointer)
#         while q:
#             curr=q.popleft() #the next parent, as a real node (the "slow" pointer)
#             if vals[i]!='#': #left child exists -> create it and queue it so it gets its own children later
#                 curr.left=TreeNode(int(vals[i]))
#                 q.append(curr.left)
#             i+=1
#             if vals[i]!='#': #right child
#                 curr.right=TreeNode(int(vals[i]))
#                 q.append(curr.right)
#             i+=1
#         return root
#     #why vals[i] never goes out of range: every real node wrote exactly 2 child entries (real or '#'),
#     #and every real node reads exactly 2 -> counts always match. Only real nodes are queued, so '#' gets no children

#Method 2 - DFS PREORDER (node -> left -> right) - TC O(n) for both, SC O(n) string + O(h) recursion
class Codec:

    def serialize(self, root):
        #preorder: write the node, then its whole left subtree, then its whole right subtree
        def dfs(curr):
            #base
            if not curr: #null -> mark it
                res.append('#')
                return
            #logic
            res.append(str(curr.val)) #node FIRST
            dfs(curr.left) #then left subtree
            dfs(curr.right) #then right subtree
        res=[]
        dfs(root)
        return ','.join(res) #empty tree -> "#"

    def deserialize(self, data):
        #mirror of serialize: same preorder -> build the node, then its whole left subtree, then its whole right
        #the values right after a node in the string ARE its left subtree (ending at its '#'s), then its right
        def dfs():
            nonlocal idx #needed because idx is reassigned
            #base
            val=vals[idx]
            idx+=1 #move to the next value FIRST -> that's why idx starts at -1 (first read is vals[0], the root)
            if val=='#': #null -> no node here, this branch ends
                return None
            #logic
            node=TreeNode(int(val)) #node FIRST
            node.left=dfs() #next values in the string = its whole left subtree
            node.right=dfs() #then its whole right subtree
            return node
        vals=data.split(',')
        idx=0 #incremented before each read
        return dfs()
    #why not inorder: the root is buried in the middle, so there's no way to tell where it is.
    #preorder (root first) and postorder (root last, read backwards) both work
