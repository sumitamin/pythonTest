class listNode:
    def __init__(self, v=0, n=None):
        self.val=v
        self.next=n
        # return

# class Test:
    # def dummy(l1, l2):
        #dasd



a = listNode(1)
a.next = listNode(2)
a.next.next = listNode(3)
print(a.next.val)
