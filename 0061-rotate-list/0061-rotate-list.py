class Solution:
    def rotateRight(self, head, k):
        if not head or not head.next:
            return head

        length = 1
        current = head

        while current.next:
            current = current.next
            length += 1

        k = k % length

        if k == 0:
            return head

        current.next = head

        steps = length - k
        current = head

        for i in range(steps - 1):
            current = current.next

        new_head = current.next
        current.next = None

        return new_head