from .core import problem, rng, LIST_STARTER, TREE_STARTER, harness

TreeNode = harness.TreeNode


def sorted_list(r, n, lo=-10**4, hi=10**4):
    return sorted(r.randint(lo, hi) for _ in range(n))


def random_tree(r, n, lo=-1000, hi=1000):
    """Random shape: each new node hangs off a random free child slot."""
    if n == 0:
        return []
    root = TreeNode(r.randint(lo, hi))
    slots = [(root, "left"), (root, "right")]
    for _ in range(n - 1):
        parent, side = slots.pop(r.randrange(len(slots)))
        child = TreeNode(r.randint(lo, hi))
        setattr(parent, side, child)
        slots += [(child, "left"), (child, "right")]
    return harness.from_tree(root)


def bst(values):
    root = None
    for v in values:
        if root is None:
            root = TreeNode(v)
            continue
        node = root
        while True:
            side = "left" if v < node.val else "right"
            if getattr(node, side) is None:
                setattr(node, side, TreeNode(v))
                break
            node = getattr(node, side)
    return harness.from_tree(root)


def random_bst(r, n, lo=-10**4, hi=10**4):
    values = r.sample(range(lo, hi), n)
    return bst(values), values


# ---------------- Linked List ----------------
r = rng(101)
problem(
    "merge_two_sorted_lists", "Merge Two Sorted Lists", "Easy", "Linked List", ["linked list", "recursion"],
    LIST_STARTER + """
    class Solution:
        def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
            pass
    """,
    """
    You're given the heads of two sorted linked lists, `list1` and `list2`.

    Merge them into one sorted list by linking their existing nodes together, and return the head of the merged list.
    """,
    """
    class Solution:
        def mergeTwoLists(self, list1, list2):
            dummy = tail = ListNode()
            while list1 and list2:
                if list1.val <= list2.val:
                    tail.next, list1 = list1, list1.next
                else:
                    tail.next, list2 = list2, list2.next
                tail = tail.next
            tail.next = list1 or list2
            return dummy.next
    """,
    [{"list1": [1, 3, 5], "list2": [1, 2, 6]}, {"list1": [], "list2": []}, {"list1": [], "list2": [4]}],
    [{"list1": [2], "list2": [1]}, {"list1": [1, 1, 1], "list2": [1, 1]},
     {"list1": sorted_list(r, 3000), "list2": sorted_list(r, 2000)}],
    ["Each list has `0` to `5000` nodes.", "Both lists are sorted in non-decreasing order."],
    method="mergeTwoLists", arg_types={"list1": "ListNode", "list2": "ListNode"}, return_type="ListNode",
)

r = rng(102)
problem(
    "reorder_list", "Reorder List", "Medium", "Linked List", ["linked list", "two pointers"],
    LIST_STARTER + """
    class Solution:
        def reorderList(self, head: Optional[ListNode]) -> None:
            \"\"\"Change the list in place; don't return anything.\"\"\"
            pass
    """,
    """
    You're given the head of a linked list `L0 → L1 → … → Ln-1 → Ln`.

    Rearrange it **in place** into `L0 → Ln → L1 → Ln-1 → L2 → Ln-2 → …`, alternating between the front and the back. Change the links between nodes, not the values. Your function returns nothing; the test reads the list starting from `head`.
    """,
    """
    class Solution:
        def reorderList(self, head):
            if not head:
                return
            slow = fast = head
            while fast.next and fast.next.next:
                slow, fast = slow.next, fast.next.next
            prev, cur = None, slow.next
            slow.next = None
            while cur:
                cur.next, prev, cur = prev, cur, cur.next
            first, second = head, prev
            while second:
                first.next, first = second, first.next
                second.next, second = first, second.next
    """,
    [{"head": [1, 2, 3, 4]}, {"head": [1, 2, 3, 4, 5]}, {"head": [7]}],
    [{"head": [1, 2]}, {"head": [3, 1, 2]}, {"head": [r.randint(1, 1000) for _ in range(5000)]},
     {"head": [r.randint(1, 1000) for _ in range(4999)]}],
    ["The list has `1` to `5 * 10^4` nodes."],
    method="reorderList", arg_types={"head": "ListNode"}, return_type="ListNode", returns_arg="head",
)

r = rng(103)
problem(
    "remove_nth_node_from_end", "Remove Nth Node From End of List", "Medium", "Linked List", ["linked list", "two pointers"],
    LIST_STARTER + """
    class Solution:
        def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
            pass
    """,
    """
    Given the head of a linked list, remove the `n`-th node **counting from the end** (`n = 1` is the last node) and return the head of the changed list.
    """,
    """
    class Solution:
        def removeNthFromEnd(self, head, n):
            dummy = ListNode(0, head)
            fast = slow = dummy
            for _ in range(n):
                fast = fast.next
            while fast.next:
                fast, slow = fast.next, slow.next
            slow.next = slow.next.next
            return dummy.next
    """,
    [{"head": [10, 20, 30, 40, 50], "n": 2}, {"head": [1], "n": 1}, {"head": [1, 2], "n": 1}],
    [{"head": [1, 2], "n": 2}, {"head": [5, 6, 7], "n": 3},
     {"head": list(range(3000)), "n": 1500}, {"head": list(range(3000)), "n": 3000}],
    ["The list has `1` to `3000` nodes.", "`1 <= n <=` the number of nodes."],
    followup="can you do it in a single pass?",
    method="removeNthFromEnd", arg_types={"head": "ListNode"}, return_type="ListNode",
)

r = rng(104)
problem(
    "linked_list_cycle", "Linked List Cycle", "Easy", "Linked List", ["linked list", "two pointers"],
    LIST_STARTER + """
    class Solution:
        def hasCycle(self, head: Optional[ListNode]) -> bool:
            pass
    """,
    """
    Given the head of a linked list, return `true` if the list has a **cycle**: following `next` pointers eventually brings you back to a node you've already visited. Otherwise return `false`.

    In the examples, `pos` is the index of the node the last node points back to, or `-1` for no cycle. Your function only receives `head`.
    """,
    """
    class Solution:
        def hasCycle(self, head):
            slow = fast = head
            while fast and fast.next:
                slow, fast = slow.next, fast.next.next
                if slow is fast:
                    return True
            return False
    """,
    [{"head": [3, 2, 0, -4], "pos": 1}, {"head": [1, 2], "pos": 0}, {"head": [1], "pos": -1}],
    [{"head": [], "pos": -1}, {"head": [1], "pos": 0}, {"head": [1, 2, 3], "pos": -1},
     {"head": list(range(10000)), "pos": 9999}, {"head": list(range(10000)), "pos": -1},
     {"head": [5] * 8000, "pos": 4000}],
    ["The list has `0` to `10^4` nodes.", "`pos` is `-1` or a valid index."],
    followup="can you solve it using O(1) extra memory?",
    method="hasCycle", arg_types={"head": "ListNode"}, cycle_arg={"list": "head", "pos": "pos"},
)

r = rng(105)
problem(
    "merge_k_sorted_lists", "Merge k Sorted Lists", "Hard", "Linked List", ["linked list", "heap", "divide and conquer"],
    LIST_STARTER + """
    class Solution:
        def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:
            pass
    """,
    """
    You're given an array `lists` of `k` linked lists, each sorted in ascending order.

    Merge them all into one sorted linked list and return its head.
    """,
    """
    import heapq
    class Solution:
        def mergeKLists(self, lists):
            heap = [(node.val, i, node) for i, node in enumerate(lists) if node]
            heapq.heapify(heap)
            dummy = tail = ListNode()
            while heap:
                _, i, node = heapq.heappop(heap)
                tail.next = tail = node
                if node.next:
                    heapq.heappush(heap, (node.next.val, i, node.next))
            return dummy.next
    """,
    [{"lists": [[1, 4, 5], [1, 3, 4], [2, 6]]}, {"lists": []}, {"lists": [[]]}],
    [{"lists": [[], [1]]}, {"lists": [[2], [1], [3]]},
     {"lists": [sorted_list(r, r.randint(0, 40)) for _ in range(500)]},
     {"lists": [sorted_list(r, 2000) for _ in range(10)]}],
    ["`0 <= k <= 10^4`", "Each list has at most `500` nodes, and the total is at most `10^4`."],
    method="mergeKLists", arg_types={"lists": "ListNode[]"}, return_type="ListNode",
)

# ---------------- Trees ----------------
r = rng(106)
problem(
    "invert_binary_tree", "Invert Binary Tree", "Easy", "Trees", ["binary tree", "recursion"],
    TREE_STARTER + """
    class Solution:
        def invertTree(self, root: Optional[TreeNode]) -> Optional[TreeNode]:
            pass
    """,
    """
    Given the `root` of a binary tree, mirror it: swap the left and right child of every node. Return the root.
    """,
    """
    class Solution:
        def invertTree(self, root):
            stack = [root]
            while stack:
                node = stack.pop()
                if node:
                    node.left, node.right = node.right, node.left
                    stack += [node.left, node.right]
            return root
    """,
    [{"root": [4, 2, 7, 1, 3, 6, 9]}, {"root": [2, 1, 3]}, {"root": []}],
    [{"root": [1]}, {"root": [1, 2]}, {"root": random_tree(r, 100)}, {"root": random_tree(r, 3000)}],
    ["The tree has `0` to `3000` nodes."],
    method="invertTree", arg_types={"root": "TreeNode"}, return_type="TreeNode",
)

r = rng(107)
problem(
    "maximum_depth_of_binary_tree", "Maximum Depth of Binary Tree", "Easy", "Trees", ["binary tree", "recursion", "bfs"],
    TREE_STARTER + """
    class Solution:
        def maxDepth(self, root: Optional[TreeNode]) -> int:
            pass
    """,
    """
    Given the `root` of a binary tree, return its **maximum depth**: the number of nodes on the longest path from the root down to a leaf.
    """,
    """
    class Solution:
        def maxDepth(self, root):
            best, stack = 0, [(root, 1)]
            while stack:
                node, d = stack.pop()
                if node:
                    best = max(best, d)
                    stack += [(node.left, d + 1), (node.right, d + 1)]
            return best
    """,
    [{"root": [3, 9, 20, None, None, 15, 7]}, {"root": [1, None, 2]}, {"root": []}],
    [{"root": [0]}, {"root": random_tree(r, 50)}, {"root": random_tree(r, 3000)}],
    ["The tree has `0` to `3000` nodes."],
    method="maxDepth", arg_types={"root": "TreeNode"},
)

r = rng(108)
same_big = random_tree(r, 2000)
changed = list(same_big)
changed[-1] = changed[-1] + 1
problem(
    "same_tree", "Same Tree", "Easy", "Trees", ["binary tree", "recursion"],
    TREE_STARTER + """
    class Solution:
        def isSameTree(self, p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:
            pass
    """,
    """
    Given the roots of two binary trees `p` and `q`, return `true` if they are identical: the same shape, with the same value at every node. Otherwise return `false`.
    """,
    """
    class Solution:
        def isSameTree(self, p, q):
            stack = [(p, q)]
            while stack:
                a, b = stack.pop()
                if not a and not b:
                    continue
                if not a or not b or a.val != b.val:
                    return False
                stack += [(a.left, b.left), (a.right, b.right)]
            return True
    """,
    [{"p": [1, 2, 3], "q": [1, 2, 3]}, {"p": [1, 2], "q": [1, None, 2]}, {"p": [1, 2, 1], "q": [1, 1, 2]}],
    [{"p": [], "q": []}, {"p": [], "q": [0]}, {"p": same_big, "q": same_big}, {"p": same_big, "q": changed}],
    ["Each tree has `0` to `2000` nodes."],
    method="isSameTree", arg_types={"p": "TreeNode", "q": "TreeNode"},
)

r = rng(109)
def subtree_of(tree_values):
    root = harness.to_tree(tree_values)
    nodes = []
    stack = [root]
    while stack:
        n = stack.pop()
        if n:
            nodes.append(n)
            stack += [n.left, n.right]
    return harness.from_tree(r.choice(nodes[len(nodes) // 2:]))
big_tree = random_tree(r, 2000, 0, 3)
problem(
    "subtree_of_another_tree", "Subtree of Another Tree", "Easy", "Trees", ["binary tree", "recursion"],
    TREE_STARTER + """
    class Solution:
        def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:
            pass
    """,
    """
    Given the roots of two binary trees, `root` and `subRoot`, return `true` if `root` has a node whose subtree is identical to `subRoot` (same shape and values, all the way down to the leaves). Otherwise return `false`.

    A node's subtree is the node plus all of its descendants; `root` counts as a subtree of itself.
    """,
    """
    class Solution:
        def isSubtree(self, root, subRoot):
            def key(node):
                if not node:
                    return "#"
                return f"({node.val},{key(node.left)},{key(node.right)})"
            return key(subRoot) in key(root)
    """,
    [{"root": [3, 4, 5, 1, 2], "subRoot": [4, 1, 2]}, {"root": [3, 4, 5, 1, 2, None, None, None, None, 0], "subRoot": [4, 1, 2]},
     {"root": [1, 1], "subRoot": [1]}],
    [{"root": [12], "subRoot": [2]}, {"root": [2, 1], "subRoot": [1, 2]},
     {"root": big_tree, "subRoot": subtree_of(big_tree)},
     {"root": big_tree, "subRoot": subtree_of(big_tree) + [7]}],
    ["`root` has `1` to `2000` nodes; `subRoot` has `1` to `1000`."],
    method="isSubtree", arg_types={"root": "TreeNode", "subRoot": "TreeNode"},
)

r = rng(110)
def lca_case(r, n):
    tree, values = random_bst(r, n)
    p, q = r.sample(values, 2)
    return {"root": tree, "p": p, "q": q}
problem(
    "lowest_common_ancestor_of_bst", "Lowest Common Ancestor of a Binary Search Tree", "Medium", "Trees",
    ["binary search tree"],
    TREE_STARTER + """
    class Solution:
        def lowestCommonAncestor(self, root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:
            pass
    """,
    """
    You're given the `root` of a **binary search tree** (every node's left subtree holds smaller values, its right subtree larger ones) and two of its nodes, `p` and `q`.

    Return their **lowest common ancestor**: the deepest node that has both `p` and `q` as descendants. A node counts as a descendant of itself.

    The examples show `p`, `q` and the answer by their values, but your function receives and returns `TreeNode` objects.
    """,
    """
    class Solution:
        def lowestCommonAncestor(self, root, p, q):
            node = root
            while True:
                if p.val < node.val and q.val < node.val:
                    node = node.left
                elif p.val > node.val and q.val > node.val:
                    node = node.right
                else:
                    return node
    """,
    [{"root": [6, 2, 8, 0, 4, 7, 9, None, None, 3, 5], "p": 2, "q": 8},
     {"root": [6, 2, 8, 0, 4, 7, 9, None, None, 3, 5], "p": 2, "q": 4},
     {"root": [2, 1], "p": 2, "q": 1}],
    [{"root": [5, 3, 6, 2, 4, None, None, 1], "p": 1, "q": 4}, lca_case(r, 100), lca_case(r, 3000), lca_case(r, 3000)],
    ["The tree has `2` to `10^4` nodes with distinct values.", "`p != q`, and both are in the tree."],
    method="lowestCommonAncestor", arg_types={"root": "TreeNode"}, node_args={"p": "root", "q": "root"},
    return_type="TreeNode.val",
)

r = rng(111)
problem(
    "binary_tree_level_order_traversal", "Binary Tree Level Order Traversal", "Medium", "Trees", ["binary tree", "bfs"],
    TREE_STARTER + """
    class Solution:
        def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
            pass
    """,
    """
    Given the `root` of a binary tree, return its values level by level: a list with one inner list per depth, each holding that level's values from left to right.
    """,
    """
    class Solution:
        def levelOrder(self, root):
            out, level = [], [root] if root else []
            while level:
                out.append([n.val for n in level])
                level = [c for n in level for c in (n.left, n.right) if c]
            return out
    """,
    [{"root": [3, 9, 20, None, None, 15, 7]}, {"root": [1]}, {"root": []}],
    [{"root": [1, 2, None, 3, None, 4]}, {"root": random_tree(r, 200)}, {"root": random_tree(r, 2000)}],
    ["The tree has `0` to `2000` nodes."],
    method="levelOrder", arg_types={"root": "TreeNode"},
)

r = rng(112)
valid_big, _ = random_bst(r, 3000)
broken = harness.to_tree(valid_big)
deep = broken
while deep.right and deep.right.left:
    deep = deep.right
if deep.right:
    deep.right.val = broken.val - 1  # deep in the right subtree, but smaller than the root
problem(
    "validate_binary_search_tree", "Validate Binary Search Tree", "Medium", "Trees", ["binary search tree", "recursion"],
    TREE_STARTER + """
    class Solution:
        def isValidBST(self, root: Optional[TreeNode]) -> bool:
            pass
    """,
    """
    Given the `root` of a binary tree, return `true` if it is a valid **binary search tree**:

    - every value in a node's left subtree is strictly less than the node's value,
    - every value in its right subtree is strictly greater,
    - and both subtrees are valid binary search trees too.
    """,
    """
    class Solution:
        def isValidBST(self, root):
            stack = [(root, float("-inf"), float("inf"))]
            while stack:
                node, lo, hi = stack.pop()
                if not node:
                    continue
                if not lo < node.val < hi:
                    return False
                stack += [(node.left, lo, node.val), (node.right, node.val, hi)]
            return True
    """,
    [{"root": [2, 1, 3]}, {"root": [5, 1, 4, None, None, 3, 6]}, {"root": [5, 4, 6, None, None, 3, 7]}],
    [{"root": [1]}, {"root": [2, 2, 2]}, {"root": [1, None, 1]}, {"root": valid_big},
     {"root": harness.from_tree(broken)}],
    ["The tree has `1` to `10^4` nodes.", "`-2^31 <= Node.val <= 2^31 - 1`"],
    method="isValidBST", arg_types={"root": "TreeNode"},
)

r = rng(113)
def kth_case(r, n):
    tree, values = random_bst(r, n)
    return {"root": tree, "k": r.randint(1, n)}
problem(
    "kth_smallest_element_in_bst", "Kth Smallest Element in a BST", "Medium", "Trees", ["binary search tree", "inorder traversal"],
    TREE_STARTER + """
    class Solution:
        def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
            pass
    """,
    """
    Given the `root` of a binary search tree and an integer `k`, return the `k`-th smallest value in the tree (counting from 1).
    """,
    """
    class Solution:
        def kthSmallest(self, root, k):
            stack, node = [], root
            while True:
                while node:
                    stack.append(node)
                    node = node.left
                node = stack.pop()
                k -= 1
                if k == 0:
                    return node.val
                node = node.right
    """,
    [{"root": [3, 1, 4, None, 2], "k": 1}, {"root": [5, 3, 6, 2, 4, None, None, 1], "k": 3}, {"root": [8], "k": 1}],
    [{"root": [2, 1, 3], "k": 3}, kth_case(r, 100), kth_case(r, 5000), kth_case(r, 5000)],
    ["The tree has `n` nodes, `1 <= k <= n <= 10^4`."],
    followup="if the tree changes often and you need the k-th smallest many times, how would you speed it up?",
    method="kthSmallest", arg_types={"root": "TreeNode"},
)

r = rng(114)
def traversals(tree_values):
    root = harness.to_tree(tree_values)
    pre, ino = [], []
    stack = [root]
    while stack:
        n = stack.pop()
        if n:
            pre.append(n.val)
            stack += [n.right, n.left]
    stack, node = [], root
    while stack or node:
        while node:
            stack.append(node)
            node = node.left
        node = stack.pop()
        ino.append(node.val)
        node = node.right
    return {"preorder": pre, "inorder": ino}
def distinct_tree(r, n):
    values = r.sample(range(-3000, 3000), n)
    shape = random_tree(r, n)
    it = iter(values)
    return [None if v is None else next(it) for v in shape]
problem(
    "construct_tree_from_preorder_and_inorder", "Construct Binary Tree from Preorder and Inorder Traversal", "Medium", "Trees",
    ["binary tree", "divide and conquer", "hash map"],
    TREE_STARTER + """
    class Solution:
        def buildTree(self, preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:
            pass
    """,
    """
    You're given two lists for the same binary tree, whose values are all **distinct**:

    - `preorder`: values in preorder (node, then left subtree, then right subtree),
    - `inorder`: values in inorder (left subtree, then node, then right subtree).

    Rebuild the tree and return its root.
    """,
    """
    class Solution:
        def buildTree(self, preorder, inorder):
            index = {v: i for i, v in enumerate(inorder)}
            it = iter(preorder)
            def build(lo, hi):
                if lo > hi:
                    return None
                val = next(it)
                node = TreeNode(val)
                node.left = build(lo, index[val] - 1)
                node.right = build(index[val] + 1, hi)
                return node
            return build(0, len(inorder) - 1)
    """,
    [{"preorder": [3, 9, 20, 15, 7], "inorder": [9, 3, 15, 20, 7]}, {"preorder": [-1], "inorder": [-1]},
     {"preorder": [1, 2], "inorder": [1, 2]}],
    [traversals([1, 2, 3, 4, None, None, 5]), traversals(distinct_tree(r, 100)), traversals(distinct_tree(r, 2000))],
    ["`1 <= preorder.length <= 3000`", "`inorder` has the same values as `preorder`, all distinct."],
    method="buildTree", return_type="TreeNode",
)

r = rng(115)
problem(
    "binary_tree_maximum_path_sum", "Binary Tree Maximum Path Sum", "Hard", "Trees", ["binary tree", "recursion", "dynamic programming"],
    TREE_STARTER + """
    class Solution:
        def maxPathSum(self, root: Optional[TreeNode]) -> int:
            pass
    """,
    """
    A **path** in a binary tree is a sequence of nodes where each pair of neighbors is connected by an edge, and no node appears twice. It doesn't have to pass through the root, and it can go up and then down (through a node's left child, the node, and its right child).

    Given the `root` of a non-empty tree, return the largest possible **sum of values** along any path with at least one node.
    """,
    """
    class Solution:
        def maxPathSum(self, root):
            best = float("-inf")
            order, stack = [], [root]
            while stack:
                node = stack.pop()
                if node:
                    order.append(node)
                    stack += [node.left, node.right]
            down = {None: 0}
            for node in reversed(order):
                left = max(down[node.left], 0)
                right = max(down[node.right], 0)
                best = max(best, node.val + left + right)
                down[node] = node.val + max(left, right)
            return best
    """,
    [{"root": [1, 2, 3]}, {"root": [-10, 9, 20, None, None, 15, 7]}, {"root": [-3]}],
    [{"root": [2, -1]}, {"root": [-2, -1, -3]}, {"root": [5, 4, 8, 11, None, 13, 4, 7, 2, None, None, None, 1]},
     {"root": random_tree(r, 3000)}, {"root": random_tree(r, 3000, -1000, 100)}],
    ["The tree has `1` to `3 * 10^4` nodes.", "`-1000 <= Node.val <= 1000`"],
    method="maxPathSum", arg_types={"root": "TreeNode"},
)

r = rng(116)
problem(
    "serialize_and_deserialize_binary_tree", "Serialize and Deserialize Binary Tree", "Hard", "Trees", ["binary tree", "design", "bfs"],
    TREE_STARTER + """
    class Codec:
        def serialize(self, root: Optional[TreeNode]) -> str:
            \"\"\"Encode a tree to a single string.\"\"\"
            pass

        def deserialize(self, data: str) -> Optional[TreeNode]:
            \"\"\"Decode your string back into the same tree.\"\"\"
            pass
    """,
    """
    Design a `Codec` that turns a binary tree into a **string** and back:

    - `serialize(root)` returns a string describing the tree,
    - `deserialize(data)` rebuilds exactly the same tree from that string.

    Pick any format you like. Each test calls `deserialize(serialize(root))` and checks the result matches the original tree.
    """,
    """
    from collections import deque
    class Codec:
        def serialize(self, root):
            out, queue = [], deque([root])
            while queue:
                node = queue.popleft()
                if node:
                    out.append(str(node.val))
                    queue += [node.left, node.right]
                else:
                    out.append("#")
            return ",".join(out)

        def deserialize(self, data):
            parts = data.split(",")
            if parts[0] == "#":
                return None
            root = TreeNode(int(parts[0]))
            queue, i = deque([root]), 1
            while queue:
                node = queue.popleft()
                for side in ("left", "right"):
                    if parts[i] != "#":
                        child = TreeNode(int(parts[i]))
                        setattr(node, side, child)
                        queue.append(child)
                    i += 1
            return root
    """,
    [{"root": [1, 2, 3, None, None, 4, 5]}, {"root": []}, {"root": [-7]}],
    [{"root": [1, None, 2, None, 3]}, {"root": random_tree(r, 500)}, {"root": random_tree(r, 5000)}],
    ["The tree has `0` to `10^4` nodes.", "`-1000 <= Node.val <= 1000`"],
    kind="roundtrip", **{"class": "Codec"}, methods=["serialize", "deserialize"],
    arg_types={"root": "TreeNode"}, return_type="TreeNode",
)
