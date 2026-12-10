from Set_AVL_Tree import BST_Node, Set_AVL_Tree
#######################################
# DO NOT REMOVE THIS IMPORT STATEMENT #
# DO NOT MODIFY IMPORTED CODE         #
#######################################

class Key_Val_Item:
    def __init__(self, key, val):
        self.key = key
        self.val = val

    def __str__(self):
        return "%s,%s" % (self.key, self.val)

class Part_B_Node(BST_Node):
    def subtree_update(A):
        super().subtree_update()
        #########################################
        # ADD ANY NEW SUBTREE AUGMENTATION HERE #
        #########################################
        # A.sum:            total of all values stored in A's subtree
        # A.max_prefix:     largest prefix sum over the keys in A's subtree
        # A.max_prefix_key: a key where that largest prefix sum is reached
        left_sum = A.left.sum if A.left else 0
        A.sum = left_sum + A.item.val + (A.right.sum if A.right else 0)

        # The prefix can end at A itself, inside the left subtree,
        # or inside the right subtree (after taking left subtree and A).
        through_A = left_sum + A.item.val
        A.max_prefix, A.max_prefix_key = through_A, A.item.key
        if A.left and A.left.max_prefix > A.max_prefix:
            A.max_prefix, A.max_prefix_key = A.left.max_prefix, A.left.max_prefix_key
        if A.right and through_A + A.right.max_prefix > A.max_prefix:
            A.max_prefix = through_A + A.right.max_prefix
            A.max_prefix_key = A.right.max_prefix_key

class Part_B_Tree(Set_AVL_Tree):
    def __init__(self):
        super().__init__(Part_B_Node)

    def max_prefix(self):
        '''
        Output: (k, s) | a key k stored in tree whose
                       | prefix sum s is maximum
        '''
        k, s = 0, 0
        ##################
        # YOUR CODE HERE #
        ##################
        if self.root:  # the root's augmentation already holds the answer
            k, s = self.root.max_prefix_key, self.root.max_prefix
        return (k, s)

def tastiest_slice(toppings):
    '''
    Input:  toppings | List of integer tuples (x,y,t) representing
                     | a topping at (x,y) with tastiness t
    Output: tastiest | Tuple (X,Y,T) representing a tastiest slice
                     | at (X,Y) with tastiness T
    '''
    B = Part_B_Tree()   # use data structure from part (b)
    X, Y, T = 0, 0, 0
    ##################
    # YOUR CODE HERE #
    ##################
    # Sweep a vertical cut from left to right. After adding every topping with
    # x <= current x (keyed by y), the best prefix is the best slice for this x.
    for x, y, t in sorted(toppings, key=lambda topping: topping[0]):
        B.insert(Key_Val_Item(y, t))
        best_y, best_t = B.max_prefix()
        if best_t > T:
            X, Y, T = x, best_y, best_t
    return (X, Y, T)
