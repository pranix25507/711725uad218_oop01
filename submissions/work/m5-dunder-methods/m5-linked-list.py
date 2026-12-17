class Node:
    def __init__(self, value):
        self.value = value
        self.next = None


class LinkedList:
    def __init__(self):
        self.head = None

    def append(self, value):
        new_node = Node(value)

        if self.head is None:
            self.head = new_node
        else:
            current = self.head
            while current.next:
                current = current.next
            current.next = new_node

    def __len__(self):
        count = 0
        current = self.head
        while current:
            count += 1
            current = current.next
        return count

    def __iter__(self):
        current = self.head
        while current:
            yield current.value
            current = current.next

    def __repr__(self):
        return " -> ".join(str(v) for v in self) if self.head else "empty"


lst = LinkedList()
print(lst)

lst.append(1)
lst.append(2)
lst.append(3)
print(lst)

print(len(lst), 2 in lst, 5 in lst)

lst2 = LinkedList()
lst2.append(10)
lst2.append(20)
lst2.append(30)
print(list(lst2))