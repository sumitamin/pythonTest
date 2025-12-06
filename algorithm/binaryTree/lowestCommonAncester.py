class BinaryTree(object):
    def __init__(self, val):
        self.value = val
        self.right = None
        self.left = None

def findAncester(v,x,y):
    if (v.value == x or v.value == y): return True
    foundL = False
    foundR = False
    if (v.left and v.left.value != None): foundL = findAncester(v.left,x,y)
    if (v.right and v.right.value != None): foundR = findAncester(v.right,x,y)
    if (foundL and foundR): return v.value
    if (foundL > 0): return foundL
    if (foundR > 0): return foundR
    


tree = BinaryTree(6)
tree.right = BinaryTree(5)
tree.left = BinaryTree(7)
tree.left.right = BinaryTree(1)
tree.left.left = BinaryTree(3)
tree.left.right.right = BinaryTree(2)
tree.left.right.left = BinaryTree(9)

print(findAncester(tree, 3, 9))