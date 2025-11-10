# 将两个升序链表合并为一个新的 升序 链表并返回。新链表是通过拼接给定的两个链表的所有节点组成的。
# 输入：l1 = [1,2,4], l2 = [1,3,4]
# 输出：[1,1,2,3,4,4]
# 示例 2：
#
# 输入：l1 = [], l2 = []
# 输出：[]
# 示例 3：
#
# 输入：l1 = [], l2 = [0]
# 输出：[0]
# Definition for singly-linked list.
class ListNode(object):
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next
    def creatnode(self):
        node1 = ListNode(1)
        node2 = ListNode(2)
        node3 = ListNode(3)
        node4 = ListNode(4)
        node1.next = node2
        node2.next = node3
        node3.next = node4
        node4.next = None
        return node3
    def printnode(self,head):
        current = head
        while current is not None:
            print(current.val,end='->')
            current = current.next
        print(None)
    def comparenode(self,l1,l2):
        dmmy =  ListNode(0)
        currrt = dmmy
        while l1 and l2:
            if l1.val <= l2.val:
                currrt.next = l1
                l1 = l1.next
            else:
                currrt.next = l2
                l2 = l2.next
            currrt = currrt.next
        if l1 is not None:
            currrt.next = l1
        else:
            currrt.next = l2

if __name__ == '__main__':
    L = ListNode()
    L.printnode(L.creatnode())







